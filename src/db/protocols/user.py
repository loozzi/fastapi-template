from typing import Protocol, TypeVar, Optional
from src.db.protocols.common import ID

class UserProtocol(Protocol[ID]):
    id: ID
    email: str
    username: str
    hashed_password: str
    is_active: bool
    is_superuser: bool
    is_verified: bool
    name: str
    image: Optional[str]
    password_salt: Optional[str]

U = TypeVar("U", bound=UserProtocol)