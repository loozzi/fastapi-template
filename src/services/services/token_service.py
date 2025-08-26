# src/services/token_service.py

from typing import Optional, List, Dict, Any
from uuid import UUID
from datetime import datetime, timezone
import secrets
import jwt

from src.db import TokenDatabaseDependency, UserDatabaseDependency
from src.models import api_schemas, model_validate
from src.utils import default_expiration
from src.config import settings
from src.services.services.base_service import (
    BaseService,
    BaseReadOnlyService,
    ValidationError,
    NotFoundError,
    AuthenticationError
)

config = settings.get_all()
JWT_ALGORITHM = "HS256"


class TokenService(BaseReadOnlyService[api_schemas.TokenRead, dict, UUID]):
    """Service layer for token operations."""
    
    def __init__(self, token_db: TokenDatabaseDependency, user_db: UserDatabaseDependency):
        self.token_db = token_db
        self.user_db = user_db
        self.token_algorithm = config.token_algorithm or JWT_ALGORITHM
        self.token_secret = config.token_secret or "RANDOM"
    
    def _generate_token(self, user_id: UUID, expiration: datetime) -> str:
        data = {"usr": str(user_id), "exp": expiration}
        return jwt.encode(data, self.token_secret, algorithm=self.token_algorithm)
    
    async def get_by_id(self, token_id: UUID) -> Optional[api_schemas.TokenRead]:
        """Get token by ID."""
        token = await self.token_db.get(token_id)
        if not token:
            return None
        return model_validate(api_schemas.TokenRead, token)
    
    async def get_by_token_string(self, token_string: str) -> Optional[api_schemas.TokenReadWithOwner]:
        """Get token by token string with owner information."""
        token = await self.token_db.get_by_token(token_string)
        if not token:
            return None
        return model_validate(api_schemas.TokenReadWithOwner, token)
    
    async def get_user_tokens(self, user_id: UUID) -> List[api_schemas.TokenRead]:
        """Get all tokens for a user."""
        tokens = await self.token_db.get_by_owner_id(user_id)
        return [model_validate(api_schemas.TokenRead, token) for token in tokens]
    
    async def create(self, create_data: dict) -> api_schemas.TokenRead:
        """Create a new token (using dict for flexibility)."""
        user_id = create_data.get("user_id")
        expiration = create_data.get("expiration")
        
        if not user_id:
            raise ValidationError("user_id is required to create a token")
        
        return await self.create_token(user_id, expiration)
    
    async def create_token(
        self, 
        user_id: UUID, 
        expiration: Optional[datetime] = None
    ) -> api_schemas.TokenRead:
        """Create a new token for a user."""
        # Verify user exists
        user = await self.user_db.get(user_id)
        if not user:
            raise NotFoundError(f"User with id {user_id} not found")
        
        # Check if user is active
        if not user.is_active:
            raise ValidationError(f"Cannot create token for inactive user {user_id}")
        
        # Set expiration
        if expiration is None:
            expiration = default_expiration(config.token_default_exp)
        # Generate token string
        token_string = self._generate_token(user_id, expiration)
        
        # Create token
        create_dict = {
            "token": token_string,
            "owner_id": user_id,
            "expiration": expiration
        }
        
        try:
            token = await self.token_db.create(create_dict)
            return model_validate(api_schemas.TokenRead, token)
        except Exception as e:
            raise ValidationError(f"Failed to create token: {str(e)}")

    
    async def validate_token(self, token_string: str) -> api_schemas.TokenValidationResponse:
        """Validate a token and return validation response."""
        token = await self.token_db.get_by_token(token_string)
        
        if not token:
            return api_schemas.TokenValidationResponse(
                valid=False,
                user=None,
                expires_at=None
            )
        
        # Check if token is expired
        now = datetime.now(timezone.utc)
        if token.expiration < now:
            return api_schemas.TokenValidationResponse(
                valid=False,
                user=None,
                expires_at=token.expiration
            )
        
        # Get user information
        user = await self.user_db.get(token.owner_id)
        if not user or not user.is_active:
            return api_schemas.TokenValidationResponse(
                valid=False,
                user=None,
                expires_at=token.expiration
            )
        
        return api_schemas.TokenValidationResponse(
            valid=True,
            user=model_validate(api_schemas.UserRead, user),
            expires_at=token.expiration
        )
    
    async def delete(self, token_id: UUID) -> bool:
        """Revoke (delete) a token."""
        try:
            await self.token_db.delete(token_id)
            return True
        except Exception:
            return False
    
    async def revoke_token(self, token_id: UUID) -> bool:
        """Revoke (delete) a token - alias for delete."""
        return await self.delete(token_id)
    
    async def revoke_user_tokens(self, user_id: UUID) -> int:
        """Revoke all tokens for a user."""
        tokens = await self.token_db.get_by_owner_id(user_id)
        count = 0
        
        for token in tokens:
            try:
                await self.token_db.delete(token.id)
                count += 1
            except Exception:
                continue
        
        return count
    
    async def revoke_token_by_string(self, token_string: str) -> bool:
        """Revoke a token by its string value."""
        token = await self.token_db.get_by_token(token_string)
        if not token:
            return False
        
        return await self.delete(token.id)
    
    async def cleanup_expired_tokens(self) -> int:
        """Clean up expired tokens."""
        try:
            return await self.token_db.delete_expired()
        except Exception as e:
            raise ValidationError(f"Failed to cleanup expired tokens: {str(e)}")
    
    async def get_token_stats(self, user_id: UUID) -> Dict[str, Any]:
        """Get token statistics for a user."""
        tokens = await self.token_db.get_by_owner_id(user_id)
        now = datetime.now(timezone.utc)
        
        active_tokens = [t for t in tokens if t.expiration > now]
        expired_tokens = [t for t in tokens if t.expiration <= now]
        
        return {
            "total_tokens": len(tokens),
            "active_tokens": len(active_tokens),
            "expired_tokens": len(expired_tokens),
            "oldest_token": min([t.timestamp for t in tokens]) if tokens else None,
            "newest_token": max([t.timestamp for t in tokens]) if tokens else None,
        }
    
    async def is_token_valid(self, token_string: str) -> bool:
        """Simple check if token is valid."""
        validation = await self.validate_token(token_string)
        return validation.valid
    
    async def get_user_from_token(self, token_string: str) -> Optional[api_schemas.UserRead]:
        """Get user information from token string."""
        validation = await self.validate_token(token_string)
        return validation.user if validation.valid else None

    async def token_exist(self, token_id: UUID) -> bool:
        token = await self.token_db.get(token_id)
        return token is not None


# Service factory function for dependency injection
def get_token_service(
    token_db: TokenDatabaseDependency, 
    user_db: UserDatabaseDependency
) -> TokenService:
    """Factory function to create TokenService instance."""
    return TokenService(token_db, user_db)