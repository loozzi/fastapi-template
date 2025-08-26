from typing import Protocol, TypeVar
from datetime import datetime
from src.db.protocols.common import ID

class SettingsProtocol(Protocol[ID]):
    id: ID
    key: str
    value: str
    data_type: str  # SettingDataType enum
    timestamp: datetime

class UserPreferencesProtocol(Protocol[ID]):
    id: ID
    owner_id: ID
    key: str
    value: str
    data_type: str  # SettingDataType enum
    updated_at: datetime

UP = TypeVar("UP", bound=UserPreferencesProtocol)
S = TypeVar("S", bound=SettingsProtocol)