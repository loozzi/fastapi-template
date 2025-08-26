from typing import Protocol, TypeVar
from datetime import datetime
from src.db.protocols.common import ID

class AIMessageProtocol(Protocol[ID]):
    id: ID
    type: str  # MessageType enum
    content: str
    timestamp: datetime
    file_id: ID

AIM = TypeVar("AIM", bound=AIMessageProtocol)