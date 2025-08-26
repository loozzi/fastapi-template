from typing import Protocol, TypeVar, Optional, List
from datetime import datetime
from src.db.protocols.common import ID

class TuningResultProtocol(Protocol[ID]):
    id: ID
    original_sql: str 
    optimized_sql: str 
    dbms: str
    execution_time_before: float 
    execution_time_after: float   
    improvements: Optional[List[str]]
    attachments: Optional[List[str]]
    timestamp: datetime
    history_id: ID  

TR = TypeVar("TR", bound=TuningResultProtocol)