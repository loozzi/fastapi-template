from typing import Any, Optional, List
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from src.db.adapters.tuning_history import TuningHistoryDatabaseDependency, BaseTuningHistoryDatabase
from src.db.protocols.common import ID
from src.models import TuningHistory

class SQLAlchemyTuningHistoryDatabase(BaseTuningHistoryDatabase[TuningHistory, ID]):
    """SQLAlchemy implementation of tuning history database operations."""
    
    def __init__(self, session: AsyncSession):
        self.session = session
    
    async def get(self, id: ID) -> Optional[TuningHistory]:
        """Get a single history entry by id."""
        stmt = select(TuningHistory).where(TuningHistory.id == id)
        result = await self.session.execute(stmt)
        return result.scalar_one_or_none()
    
    async def get_by_file_id(self, file_id: ID) -> List[TuningHistory]:
        """Get all history entries for a file."""
        stmt = select(TuningHistory).where(TuningHistory.file_id == file_id).order_by(TuningHistory.timestamp.desc())
        result = await self.session.execute(stmt)
        return list(result.scalars().all())
    
    async def create(self, create_dict: dict[str, Any]) -> TuningHistory:
        """Create a history entry."""
        history = TuningHistory(**create_dict)
        self.session.add(history)
        await self.session.commit()
        await self.session.refresh(history)
        return history
