from typing import Any, Generic, Optional, List
from abc import ABC, abstractmethod
from src.typings import DependencyCallable
from src.db.protocols.common import ID
from src.db.protocols.tuning_history import TuningHistoryProtocol, TH

class BaseTuningHistoryDatabase(Generic[TH, ID], ABC):
    """Base adapter for tuning history operations."""
    
    @abstractmethod
    async def get(self, id: ID) -> Optional[TH]:
        """Get a single history entry by id."""
        raise NotImplementedError()
    
    @abstractmethod
    async def get_by_file_id(self, file_id: ID) -> List[TH]:
        """Get all history entries for a file."""
        raise NotImplementedError()
    
    @abstractmethod
    async def create(self, create_dict: dict[str, Any]) -> TH:
        """Create a history entry."""
        raise NotImplementedError()

TuningHistoryDatabaseDependency = DependencyCallable[BaseTuningHistoryDatabase[TH, ID]]