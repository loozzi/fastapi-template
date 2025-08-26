from typing import Protocol, TypeVar, Optional
from datetime import datetime
from src.db.protocols.common import ID

class TuningResultReviewProtocol(Protocol[ID]):
    id: ID
    user_rating: str  # RatingType enum
    feedback: Optional[str]
    timestamp: datetime
    result_id: ID  
    owner_id: ID

TRR = TypeVar("TRR", bound=TuningResultReviewProtocol)