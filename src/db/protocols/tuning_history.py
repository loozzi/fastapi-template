from typing import Protocol, TypeVar
from datetime import datetime
from src.db.protocols.common import ID

class TuningHistoryProtocol(Protocol[ID]):
    id: ID
    dbms: str
    query: str  # shortened text of original_sql
    result: str  # shortened text of optimized_sql
    performance: float
    file_id: ID
    timestamp: datetime

TH = TypeVar("TH", bound=TuningHistoryProtocol)
