from typing import Protocol, TypeVar
from datetime import datetime
from src.db.protocols.common import ID

class TokenProtocol(Protocol[ID]):
    id: ID
    token: str
    owner_id: ID
    timestamp: datetime
    expiration: datetime

T = TypeVar("T", bound=TokenProtocol)
