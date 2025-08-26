from typing import Any, Generic, Optional, List
from abc import ABC, abstractmethod
from src.typings import DependencyCallable
from src.db.protocols.common import ID
from src.db.protocols.tuning_file import TuningFileProtocol, TF, TuningFilePreferencesProtocol, TFP

class BaseTuningFileDatabase(Generic[TF, ID], ABC):
    """Base adapter for tuning file operations."""
    
    @abstractmethod
    async def get(self, id: ID) -> Optional[TF]:
        """Get a single tuning file by id."""
        raise NotImplementedError()
    
    @abstractmethod
    async def get_by_owner_id(self, owner_id: ID) -> List[TF]:
        """Get all files for an owner."""
        raise NotImplementedError()
    
    @abstractmethod
    async def create(self, create_dict: dict[str, Any]) -> TF:
        """Create a tuning file."""
        raise NotImplementedError()
    
    @abstractmethod
    async def update(self, id: ID, update_dict: dict[str, Any]) -> TF:
        """Update a tuning file."""
        raise NotImplementedError()
    
    @abstractmethod
    async def delete(self, id: ID) -> None:
        """Delete a tuning file."""
        raise NotImplementedError()

class BaseTuningFilePreferencesDatabase(Generic[TFP, ID], ABC):
    """Base adapter for tuning file preferences operations."""
    
    @abstractmethod
    async def get(self, id: ID) -> Optional[TFP]:
        """Get preferences by id."""
        raise NotImplementedError()
    
    @abstractmethod
    async def get_by_file_id(self, file_id: ID) -> Optional[TFP]:
        """Get preferences for a file."""
        raise NotImplementedError()
    
    @abstractmethod
    async def create(self, create_dict: dict[str, Any]) -> TFP:
        """Create file preferences."""
        raise NotImplementedError()
    
    @abstractmethod
    async def update(self, id: ID, update_dict: dict[str, Any]) -> TFP:
        """Update file preferences."""
        raise NotImplementedError()
    
    @abstractmethod
    async def delete(self, id: ID) -> None:
        """Delete file preferences."""
        raise NotImplementedError()

TuningFilePreferencesDatabaseDependency = DependencyCallable[BaseTuningFilePreferencesDatabase[TFP, ID]]
TuningFileDatabaseDependency = DependencyCallable[BaseTuningFileDatabase[TF, ID]]