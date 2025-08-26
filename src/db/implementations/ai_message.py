from typing import Any, Optional, List
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, delete
from src.db.adapters.ai_message import AIMessageDatabaseDependency, BaseAIMessageDatabase
from src.db.protocols.common import ID
from src.models import AIMessage

class SQLAlchemyAIMessageDatabase(BaseAIMessageDatabase[AIMessage, ID]):
    """SQLAlchemy implementation of AI message database operations."""
    
    def __init__(self, session: AsyncSession):
        self.session = session
    
    async def get(self, id: ID) -> Optional[AIMessage]:
        """Get a single AI message by id."""
        stmt = select(AIMessage).where(AIMessage.id == id)
        result = await self.session.execute(stmt)
        return result.scalar_one_or_none()
    
    async def get_by_file_id(self, file_id: ID) -> List[AIMessage]:
        """Get all AI messages for a file."""
        stmt = select(AIMessage).where(AIMessage.file_id == file_id).order_by(AIMessage.timestamp)
        result = await self.session.execute(stmt)
        return list(result.scalars().all())
    
    async def create(self, create_dict: dict[str, Any]) -> AIMessage:
        """Create an AI message."""
        message = AIMessage(**create_dict)
        self.session.add(message)
        await self.session.commit()
        await self.session.refresh(message)
        return message
    
    async def update(self, id: ID, update_dict: dict[str, Any]) -> AIMessage:
        """Update an AI message."""
        message = await self.get(id)
        if not message:
            raise ValueError(f"AIMessage with id {id} not found")
        
        for key, value in update_dict.items():
            setattr(message, key, value)
        
        await self.session.commit()
        await self.session.refresh(message)
        return message
    
    async def delete(self, id: ID) -> None:
        """Delete an AI message."""
        stmt = delete(AIMessage).where(AIMessage.id == id)
        await self.session.execute(stmt)
        await self.session.commit()
