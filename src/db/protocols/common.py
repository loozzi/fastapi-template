from typing import TypeVar, Protocol

# Define type variables
ID = TypeVar("ID")

class MessageTypeProtocol(Protocol):
    user: str
    ai: str

class RatingTypeProtocol(Protocol):
    pass  # Enum values will be defined in your models

class SettingDataTypeProtocol(Protocol):
    pass  # Enum values will be defined in your models