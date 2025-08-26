from typing import Any, Optional, List
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from src.db.adapters.tuning_result_review import TuningResultReviewDatabaseDependency, BaseTuningResultReviewDatabase
from src.db.protocols.common import ID
from src.models import TuningResultReview

class SQLAlchemyTuningResultReviewDatabase(BaseTuningResultReviewDatabase[TuningResultReview, ID]):
    """SQLAlchemy implementation of tuning result review database operations."""
    
    def __init__(self, session: AsyncSession):
        self.session = session
    
    async def get(self, id: ID) -> Optional[TuningResultReview]:
        """Get a single review by id."""
        stmt = select(TuningResultReview).where(TuningResultReview.id == id)
        result = await self.session.execute(stmt)
        return result.scalar_one_or_none()
    
    async def get_by_owner_id(self, owner_id: ID) -> List[TuningResultReview]:
        """Get all reviews for an owner."""
        stmt = select(TuningResultReview).where(TuningResultReview.owner_id == owner_id).order_by(TuningResultReview.timestamp.desc())
        result = await self.session.execute(stmt)
        return list(result.scalars().all())
    
    async def get_by_result_id(self, result_id: ID) -> List[TuningResultReview]:
        """Get all reviews for a result."""
        stmt = select(TuningResultReview).where(TuningResultReview.result_id == result_id).order_by(TuningResultReview.timestamp.desc())
        result = await self.session.execute(stmt)
        return list(result.scalars().all())
    
    async def create(self, create_dict: dict[str, Any]) -> TuningResultReview:
        """Create a review."""
        review = TuningResultReview(**create_dict)
        self.session.add(review)
        await self.session.commit()
        await self.session.refresh(review)
        return review
    
    async def update(self, id: ID, update_dict: dict[str, Any]) -> TuningResultReview:
        """Update a review."""
        review = await self.get(id)
        if not review:
            raise ValueError(f"TuningResultReview with id {id} not found")
        
        for key, value in update_dict.items():
            setattr(review, key, value)
        
        await self.session.commit()
        await self.session.refresh(review)
        return review