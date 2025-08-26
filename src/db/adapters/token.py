from typing import Any, Generic, Optional, List
from abc import ABC, abstractmethod
from src.typings import DependencyCallable
from src.db.protocols.common import ID
from src.db.protocols.token import TokenProtocol, T

class BaseTokenDatabase(Generic[T, ID], ABC):
    """Base adapter for token operations."""
    
    @abstractmethod
    async def get(self, id: ID) -> Optional[T]:
        """Get a single token by id."""
        raise NotImplementedError()
    
    @abstractmethod
    async def get_by_token(self, token: str) -> Optional[T]:
        """Get a token by token string."""
        raise NotImplementedError()
    
    @abstractmethod
    async def get_by_owner_id(self, owner_id: ID) -> List[T]:
        """Get all tokens for an owner."""
        raise NotImplementedError()
    
    @abstractmethod
    async def create(self, create_dict: dict[str, Any]) -> T:
        """Create a token."""
        raise NotImplementedError()
    
    @abstractmethod
    async def delete(self, id: ID) -> None:
        """Delete a token."""
        raise NotImplementedError()
    
    @abstractmethod
    async def delete_expired(self) -> int:
        """Delete expired tokens and return count."""
        raise NotImplementedError()

TokenDatabaseDependency = DependencyCallable[BaseTokenDatabase[T, ID]]