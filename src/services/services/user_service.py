

from typing import Optional, Dict
from uuid import UUID
import secrets
from passlib.context import CryptContext

from src.db import UserDatabaseDependency
from src.models import api_schemas, model_validate
from src.services.services.base_service import (
    BaseService, 
    ValidationError, 
    NotFoundError, 
    ConflictError, 
    AuthenticationError
)
from src.utils.logging import logger


class UserService(BaseService[api_schemas.UserRead, api_schemas.UserCreate, api_schemas.UserUpdate, UUID]):
    
    def __init__(self, user_db: UserDatabaseDependency):
        self.user_db = user_db
        self.pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")
        logger.info("UserService initialized")
    
    def _hash_password(self, password: str, salt: Optional[str] = None) -> Dict[str, str]:
        logger.debug("Hashing password")
        if salt is None:
            salt = secrets.token_hex(16)
            logger.debug("Generated new salt for password hashing")
        
        # Combine password and salt
        password_with_salt = f"{password}{salt}"
        password_hash = self.pwd_context.hash(password_with_salt)
        
        logger.debug("Password successfully hashed")
        return {
            "password_hash": password_hash,
            "password_salt": salt
        }
    
    def _verify_password(self, password: str, password_hash: str, salt: str) -> bool:
        logger.debug("Verifying password")
        password_with_salt = f"{password}{salt}"
        is_valid = self.pwd_context.verify(password_with_salt, password_hash)
        logger.debug(f"Password verification result: {'valid' if is_valid else 'invalid'}")
        return is_valid
    
    async def get_by_id(self, user_id: UUID) -> Optional[api_schemas.UserRead]:
        logger.info(f"Getting user by ID: {user_id}")
        try:
            user = await self.user_db.get(user_id)
            if not user:
                logger.info(f"User not found with ID: {user_id}")
                return None
            
            logger.info(f"User found with ID: {user_id}")
            return model_validate(api_schemas.UserRead, user)
        except Exception as e:
            logger.error(f"Error getting user by ID {user_id}: {str(e)}")
            raise
    
    async def get_by_username(self, username: str) -> Optional[api_schemas.UserRead]:
        logger.info(f"Getting user by username: {username}")
        try:
            user = await self.user_db.get_by_username(username)
            if not user:
                logger.info(f"User not found with username: {username}")
                return None
            
            logger.info(f"User found with username: {username}")
            return model_validate(api_schemas.UserRead, user)
        except Exception as e:
            logger.error(f"Error getting user by username {username}: {str(e)}")
            raise
    
    async def get_by_email(self, email: str) -> Optional[api_schemas.UserRead]:
        logger.info(f"Getting user by email: {email}")
        try:
            user = await self.user_db.get_by_email(email)
            if not user:
                logger.info(f"User not found with email: {email}")
                return None
            
            logger.info(f"User found with email: {email}")
            return model_validate(api_schemas.UserRead, user)
        except Exception as e:
            logger.error(f"Error getting user by email {email}: {str(e)}")
            raise
    
    async def create(self, user_create: api_schemas.UserCreate) -> api_schemas.UserRead:
        logger.info(f"Creating new user with username: {user_create.username}, email: {user_create.email}")
        
        try:
            # Check if username already exists
            existing_user = await self.user_db.get_by_username(user_create.username)
            if existing_user:
                logger.warning(f"User creation failed - username already exists: {user_create.username}")
                raise ConflictError(f"Username '{user_create.username}' already exists")
            
            # Check if email already exists
            existing_email = await self.user_db.get_by_email(user_create.email)
            if existing_email:
                logger.warning(f"User creation failed - email already exists: {user_create.email}")
                raise ConflictError(f"Email '{user_create.email}' already exists")
            
            logger.debug("Username and email availability confirmed")
            
            # Hash password
            password_data = self._hash_password(user_create.password)
            
            # Prepare create dict
            create_dict = user_create.create_update_dict()
            create_dict.update({
                "password_hash": password_data["password_hash"],
                "password_salt": password_data["password_salt"]
            })
            
            # Remove password from dict
            create_dict.pop("password", None)
            
            # Create user
            user = await self.user_db.create(create_dict)
            logger.info(f"User successfully created with ID: {user.id}, username: {user_create.username}")
            return model_validate(api_schemas.UserRead, user)
            
        except (ConflictError, ValidationError):
            raise
        except Exception as e:
            logger.error(f"Unexpected error creating user {user_create.username}: {str(e)}")
            raise ValidationError(f"Failed to create user: {str(e)}")
    
    async def update(
        self, 
        user_id: UUID, 
        user_update: api_schemas.UserUpdate,
        is_admin: bool = False
    ) -> api_schemas.UserRead:
        logger.info(f"Updating user with ID: {user_id}, admin_mode: {is_admin}")
        
        try:
            # Check if user exists
            existing_user = await self.user_db.get(user_id)
            if not existing_user:
                logger.warning(f"User update failed - user not found: {user_id}")
                raise NotFoundError(f"User with id {user_id} not found")
            
            # Check for username conflicts
            if user_update.username and user_update.username != existing_user.username:
                logger.debug(f"Checking username availability for update: {user_update.username}")
                username_conflict = await self.user_db.get_by_username(user_update.username)
                if username_conflict and username_conflict.id != user_id:
                    logger.warning(f"User update failed - username conflict: {user_update.username}")
                    raise ConflictError(f"Username '{user_update.username}' already exists")
            
            # Check for email conflicts
            if user_update.email and user_update.email != existing_user.email:
                logger.debug(f"Checking email availability for update: {user_update.email}")
                email_conflict = await self.user_db.get_by_email(user_update.email)
                if email_conflict and email_conflict.id != user_id:
                    logger.warning(f"User update failed - email conflict: {user_update.email}")
                    raise ConflictError(f"Email '{user_update.email}' already exists")
            
            # Prepare update dict
            if is_admin:
                update_dict = user_update.create_update_dict_superuser()
                logger.debug("Using admin update permissions")
            else:
                update_dict = user_update.create_update_dict()
                logger.debug("Using standard update permissions")
            
            # Log fields being updated (excluding sensitive data)
            update_fields = [key for key in update_dict.keys() if key not in ['password_hash', 'password_salt']]
            if update_fields:
                logger.info(f"Updating user {user_id} fields: {', '.join(update_fields)}")
            
            # Update user
            user = await self.user_db.update(user_id, update_dict)
            logger.info(f"User successfully updated with ID: {user_id}")
            return model_validate(api_schemas.UserRead, user)
            
        except (NotFoundError, ConflictError, ValidationError):
            raise
        except Exception as e:
            logger.error(f"Unexpected error updating user {user_id}: {str(e)}")
            raise ValidationError(f"Failed to update user: {str(e)}")
    
    async def update_password(
        self, 
        user_id: UUID, 
        current_password: str, 
        new_password: str
    ) -> api_schemas.UserPasswordUpdate:
        """Update user password."""
        logger.info(f"Updating password for user: {user_id}")
        
        try:
            # Get user password data
            password_data = await self.user_db.get_password(user_id)
            if not password_data:
                logger.warning(f"Password update failed - user not found: {user_id}")
                raise NotFoundError(f"User with id {user_id} not found")
            
            # Verify current password
            if not self._verify_password(
                current_password, 
                password_data["password_hash"], 
                password_data["password_salt"]
            ):
                logger.warning(f"Password update failed - incorrect current password for user: {user_id}")
                raise AuthenticationError("Current password is incorrect")
            
            logger.debug(f"Current password verified for user: {user_id}")
            
            # Hash new password
            new_password_data = self._hash_password(new_password)
            
            # Update password
            await self.user_db.update(user_id, {
                "password_hash": new_password_data["password_hash"],
                "password_salt": new_password_data["password_salt"]
            })
            
            logger.info(f"Password successfully updated for user: {user_id}")
            return api_schemas.UserPasswordUpdate(is_success=True)
            
        except (NotFoundError, AuthenticationError, ValidationError):
            raise
        except Exception as e:
            logger.error(f"Unexpected error updating password for user {user_id}: {str(e)}")
            raise ValidationError(f"Failed to update password: {str(e)}")
    
    async def authenticate_user(self, username: str, password: str) -> Optional[api_schemas.UserRead]:
        """Authenticate user by username/email and password."""
        logger.info(f"Authenticating user: {username}")
        
        try:
            # Try to get user by username first, then by email
            user = await self.user_db.get_by_username(username)
            if not user:
                logger.debug(f"User not found by username, trying email: {username}")
                user = await self.user_db.get_by_email(username)
            
            if not user:
                logger.warning(f"Authentication failed - user not found: {username}")
                return None
            
            logger.debug(f"User found for authentication: {user.username}")
            
            # Get password data
            password_data = await self.user_db.get_password(user.id)
            if not password_data:
                logger.error(f"Authentication failed - no password data for user: {user.id}")
                return None
            
            # Verify password
            if not self._verify_password(
                password, 
                password_data["password_hash"], 
                password_data["password_salt"]
            ):
                logger.warning(f"Authentication failed - invalid password for user: {username}")
                return None
            
            # Check if user is active
            if not user.is_active:
                logger.warning(f"Authentication failed - user inactive: {username}")
                return None
            
            logger.info(f"User successfully authenticated: {username}")
            return model_validate(api_schemas.UserRead, user)
            
        except Exception as e:
            logger.error(f"Unexpected error during authentication for user {username}: {str(e)}")
            return None
    
    async def verify_user(self, user_id: UUID) -> api_schemas.UserRead:
        """Verify a user's email."""
        logger.info(f"Verifying user: {user_id}")
        
        try:
            user = await self.user_db.update(user_id, {"is_verified": True})
            logger.info(f"User successfully verified: {user_id}")
            return model_validate(api_schemas.UserRead, user)
        except Exception as e:
            if "not found" in str(e).lower():
                logger.warning(f"User verification failed - user not found: {user_id}")
                raise NotFoundError(f"User with id {user_id} not found")
            logger.error(f"Unexpected error verifying user {user_id}: {str(e)}")
            raise ValidationError(f"Failed to verify user: {str(e)}")
    
    async def delete(self, user_id: UUID) -> bool:
        """Delete a user."""
        logger.info(f"Deleting user: {user_id}")
        
        try:
            await self.user_db.delete(user_id)
            logger.info(f"User successfully deleted: {user_id}")
            return True
        except Exception as e:
            logger.error(f"Error deleting user {user_id}: {str(e)}")
            return False
    
    async def user_exists(self, user_id: UUID) -> bool:
        """Check if user exists."""
        logger.debug(f"Checking if user exists: {user_id}")
        
        try:
            user = await self.user_db.get(user_id)
            exists = user is not None
            logger.debug(f"User exists check for {user_id}: {exists}")
            return exists
        except Exception as e:
            logger.error(f"Error checking if user exists {user_id}: {str(e)}")
            return False
    
    async def is_username_available(self, username: str) -> bool:
        """Check if username is available."""
        logger.debug(f"Checking username availability: {username}")
        
        try:
            user = await self.user_db.get_by_username(username)
            available = user is None
            logger.debug(f"Username availability check for {username}: {available}")
            return available
        except Exception as e:
            logger.error(f"Error checking username availability {username}: {str(e)}")
            return False
    
    async def is_email_available(self, email: str) -> bool:
        """Check if email is available."""
        logger.debug(f"Checking email availability: {email}")
        
        try:
            user = await self.user_db.get_by_email(email)
            available = user is None
            logger.debug(f"Email availability check for {email}: {available}")
            return available
        except Exception as e:
            logger.error(f"Error checking email availability {email}: {str(e)}")
            return False


# Service factory function for dependency injection
def get_user_service(user_db: UserDatabaseDependency) -> UserService:
    """Factory function to create UserService instance."""
    logger.debug("Creating UserService instance via factory")
    return UserService(user_db)