from typing import Any, Generic, Optional, Dict
from abc import ABC, abstractmethod
from src.typings import DependencyCallable
from src.db.protocols.common import ID
from src.db.protocols.user import UserProtocol, U

class BaseUserDatabase(Generic[U, ID], ABC):
    """Base adapter for user operations."""
    
    @abstractmethod
    async def get(self, id: ID) -> Optional[U]:
        """Get a single user by id."""
        raise NotImplementedError()

    @abstractmethod
    async def get_password(self, id: ID) -> Optional[Dict[str, str]]:
        """Get a single user by id."""
        raise NotImplementedError()

    @abstractmethod
    async def get_by_username(self, username: str) -> Optional[U]:
        """Get a user by username."""
        raise NotImplementedError()
    
    @abstractmethod
    async def get_by_email(self, email: str) -> Optional[U]:
        """Get a user by email."""
        raise NotImplementedError()
    
    @abstractmethod
    async def create(self, create_dict: dict[str, Any]) -> U:
        """Create a user."""
        raise NotImplementedError()
    
    @abstractmethod
    async def update(self, id: ID, update_dict: dict[str, Any]) -> U:
        """Update a user."""
        raise NotImplementedError()
    
    @abstractmethod
    async def delete(self, id: ID) -> None:
        """Delete a user."""
        raise NotImplementedError()

UserDatabaseDependency = DependencyCallable[BaseUserDatabase[U, ID]]