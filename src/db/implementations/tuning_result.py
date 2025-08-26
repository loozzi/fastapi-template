from typing import Any, Optional, List
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from src.db.adapters.tuning_result import TuningResultDatabaseDependency, BaseTuningResultDatabase
from src.db.protocols.common import ID
from src.models import TuningResult

class SQLAlchemyTuningResultDatabase(BaseTuningResultDatabase[TuningResult, ID]):
    """SQLAlchemy implementation of tuning result database operations."""
    
    def __init__(self, session: AsyncSession):
        self.session = session
    
    async def get(self, id: ID) -> Optional[TuningResult]:
        """Get a single tuning result by id."""
        stmt = select(TuningResult).where(TuningResult.id == id)
        result = await self.session.execute(stmt)
        return result.scalar_one_or_none()
    
    async def get_by_history_id(self, history_id: ID) -> List[TuningResult]:
        """Get all tuning results for a history entry."""
        stmt = select(TuningResult).where(TuningResult.history_id == history_id).order_by(TuningResult.timestamp)
        result = await self.session.execute(stmt)
        return list(result.scalars().all())
    
    async def create(self, create_dict: dict[str, Any]) -> TuningResult:
        """Create a tuning result."""
        tuning_result = TuningResult(**create_dict)
        self.session.add(tuning_result)
        await self.session.commit()
        await self.session.refresh(tuning_result)
        return tuning_result