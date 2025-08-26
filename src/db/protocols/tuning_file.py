from typing import Protocol, TypeVar
from datetime import datetime
from src.db.protocols.common import ID

class TuningFileProtocol(Protocol[ID]):
    id: ID
    owner_id: ID
    timestamp: datetime

class TuningFilePreferencesProtocol(Protocol[ID]):
    id: ID
    file_id: ID
    timestamp: datetime
    file_summary: str

TFP = TypeVar("TFP", bound=TuningFilePreferencesProtocol)
TF = TypeVar("TF", bound=TuningFileProtocol)