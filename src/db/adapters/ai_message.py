from typing import Any, Generic, Optional, List
from abc import ABC, abstractmethod
from src.typings import DependencyCallable
from src.db.protocols.common import ID
from src.db.protocols.ai_message import AIMessageProtocol, AIM

class BaseAIMessageDatabase(Generic[AIM, ID], ABC):
    """Base adapter for AI message operations."""
    
    @abstractmethod
    async def get(self, id: ID) -> Optional[AIM]:
        """Get a single AI message by id."""
        raise NotImplementedError()
    
    @abstractmethod
    async def get_by_file_id(self, file_id: ID) -> List[AIM]:
        """Get all AI messages for a file."""
        raise NotImplementedError()
    
    @abstractmethod
    async def create(self, create_dict: dict[str, Any]) -> AIM:
        """Create an AI message."""
        raise NotImplementedError()
    
    @abstractmethod
    async def update(self, id: ID, update_dict: dict[str, Any]) -> AIM:
        """Update an AI message."""
        raise NotImplementedError()
    
    @abstractmethod
    async def delete(self, id: ID) -> None:
        """Delete an AI message."""
        raise NotImplementedError()

AIMessageDatabaseDependency = DependencyCallable[BaseAIMessageDatabase[AIM, ID]]