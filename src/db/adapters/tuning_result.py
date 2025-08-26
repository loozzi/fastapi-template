from typing import Any, Generic, Optional, List
from abc import ABC, abstractmethod
from src.typings import DependencyCallable
from src.db.protocols.common import ID
from src.db.protocols.tuning_result import TuningResultProtocol, TR

class BaseTuningResultDatabase(Generic[TR, ID], ABC):
    """Base adapter for tuning result operations."""
    
    @abstractmethod
    async def get(self, id: ID) -> Optional[TR]:
        """Get a single tuning result by id."""
        raise NotImplementedError()
    
    @abstractmethod
    async def get_by_history_id(self, history_id: ID) -> List[TR]:
        """Get all tuning results for a history entry."""
        raise NotImplementedError()
    
    @abstractmethod
    async def create(self, create_dict: dict[str, Any]) -> TR:
        """Create a tuning result."""
        raise NotImplementedError()

TuningResultDatabaseDependency = DependencyCallable[BaseTuningResultDatabase[TR, ID]]