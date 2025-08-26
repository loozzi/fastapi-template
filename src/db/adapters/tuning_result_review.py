from typing import Any, Generic, Optional, List
from abc import ABC, abstractmethod
from src.typings import DependencyCallable
from src.db.protocols.common import ID
from src.db.protocols.tuning_result_review import TuningResultReviewProtocol, TRR

class BaseTuningResultReviewDatabase(Generic[TRR, ID], ABC):
    """Base adapter for tuning result review operations."""
    
    @abstractmethod
    async def get(self, id: ID) -> Optional[TRR]:
        """Get a single review by id."""
        raise NotImplementedError()
    
    @abstractmethod
    async def get_by_owner_id(self, owner_id: ID) -> List[TRR]:
        """Get all reviews for an owner."""
        raise NotImplementedError()
    
    @abstractmethod
    async def create(self, create_dict: dict[str, Any]) -> TRR:
        """Create a review."""
        raise NotImplementedError()
    
    @abstractmethod
    async def update(self, id: ID, update_dict: dict[str, Any]) -> TRR:
        """Update a review."""
        raise NotImplementedError()
    
    @abstractmethod
    async def get_by_result_id(self, result_id: ID) -> List[TRR]:
        """Get all reviews for a result."""
        raise NotImplementedError()

TuningResultReviewDatabaseDependency = DependencyCallable[BaseTuningResultReviewDatabase[TRR, ID]]
