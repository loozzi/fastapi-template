from typing import Any, Generic, Optional, List
from abc import ABC, abstractmethod
from src.typings import DependencyCallable
from src.db.protocols.common import ID
from src.db.protocols.settings import SettingsProtocol, S, UserPreferencesProtocol, UP

class BaseSettingsDatabase(Generic[S, ID], ABC):
    """Base adapter for settings operations."""
    
    @abstractmethod
    async def get(self, id: ID) -> Optional[S]:
        """Get a setting by id."""
        raise NotImplementedError()
    
    @abstractmethod
    async def get_by_key(self, key: str) -> Optional[S]:
        """Get a setting by key."""
        raise NotImplementedError()
    
    @abstractmethod
    async def get_all(self) -> List[S]:
        """Get all settings."""
        raise NotImplementedError()
    
    @abstractmethod
    async def create(self, create_dict: dict[str, Any]) -> S:
        """Create a setting."""
        raise NotImplementedError()
    
    @abstractmethod
    async def update(self, id: ID, update_dict: dict[str, Any]) -> S:
        """Update a setting."""
        raise NotImplementedError()
    
    @abstractmethod
    async def delete(self, id: ID) -> None:
        """Delete a setting."""
        raise NotImplementedError()

class BaseUserPreferencesDatabase(Generic[UP, ID], ABC):
    """Base adapter for user preferences operations."""
    
    @abstractmethod
    async def get(self, id: ID) -> Optional[UP]:
        """Get a user preference by id."""
        raise NotImplementedError()
    
    @abstractmethod
    async def get_by_owner_and_key(self, owner_id: ID, key: str) -> Optional[UP]:
        """Get a user preference by owner and key."""
        raise NotImplementedError()
    
    @abstractmethod
    async def get_by_owner_id(self, owner_id: ID) -> List[UP]:
        """Get all preferences for a user."""
        raise NotImplementedError()
    
    @abstractmethod
    async def create(self, create_dict: dict[str, Any]) -> UP:
        """Create a user preference."""
        raise NotImplementedError()
    
    @abstractmethod
    async def update(self, id: ID, update_dict: dict[str, Any]) -> UP:
        """Update a user preference."""
        raise NotImplementedError()
    
    @abstractmethod
    async def delete(self, id: ID) -> None:
        """Delete a user preference."""
        raise NotImplementedError()

UserPreferencesDatabaseDependency = DependencyCallable[BaseUserPreferencesDatabase[UP, ID]]
SettingsDatabaseDependency = DependencyCallable[BaseSettingsDatabase[S, ID]]
