from typing import Any, Optional, List
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, delete
from datetime import datetime, timezone
from src.db.adapters.token import TokenDatabaseDependency, BaseTokenDatabase
from src.db.protocols.common import ID
from src.models import Token

class SQLAlchemyTokenDatabase(BaseTokenDatabase[Token, ID]):
    """SQLAlchemy implementation of token database operations."""
    
    def __init__(self, session: AsyncSession):
        self.session = session
    
    async def get(self, id: ID) -> Optional[Token]:
        """Get a single token by id."""
        stmt = select(Token).where(Token.id == id)
        result = await self.session.execute(stmt)
        return result.scalar_one_or_none()
    
    async def get_by_token(self, token: str) -> Optional[Token]:
        """Get a token by token string."""
        stmt = select(Token).where(Token.token == token)
        result = await self.session.execute(stmt)
        return result.scalar_one_or_none()
    
    async def get_by_owner_id(self, owner_id: ID) -> List[Token]:
        """Get all tokens for an owner."""
        stmt = select(Token).where(Token.owner_id == owner_id)
        result = await self.session.execute(stmt)
        return list(result.scalars().all())
    
    async def create(self, create_dict: dict[str, Any]) -> Token:
        """Create a token."""
        token = Token(**create_dict)
        self.session.add(token)
        await self.session.commit()
        await self.session.refresh(token)
        return token
    
    async def delete(self, id: ID) -> None:
        """Delete a token."""
        stmt = delete(Token).where(Token.id == id)
        await self.session.execute(stmt)
        await self.session.commit()
    
    async def delete_expired(self) -> int:
        """Delete expired tokens and return count."""
        now = datetime.now(timezone.utc)
        stmt = delete(Token).where(Token.expiration < now)
        result = await self.session.execute(stmt)
        await self.session.commit()
        return result.rowcount