from pydantic import BaseModel, ConfigDict, Field
from datetime import datetime
from typing import Optional, List
from uuid import UUID
from src.models.api_schemas.base import CreateUpdateDictModel
from src.models.api_schemas.pydantic_compat import PYDANTIC_V2

class TokenBase(CreateUpdateDictModel):
    """Base token schema."""
    pass

class TokenCreate(CreateUpdateDictModel):
    """Schema for creating a new token."""
    owner_id: UUID = Field(..., description="ID of the token owner")
    token: str = Field(..., description="Token string")
    expiration: Optional[datetime] = Field(None, description="Token expiration datetime")

class TokenRead(TokenBase):
    """Schema for reading token information."""
    id: UUID
    token: str
    owner_id: UUID
    timestamp: datetime
    expiration: datetime
    
    if PYDANTIC_V2:  # pragma: no cover
        model_config = ConfigDict(from_attributes=True)
    else:  # pragma: no cover
        class Config:
            orm_mode = True

class TokenReadWithOwner(TokenRead):
    """Schema for reading token with owner information."""
    owner: "UserRead"
    
    if PYDANTIC_V2:  # pragma: no cover
        model_config = ConfigDict(from_attributes=True)
    else:  # pragma: no cover
        class Config:
            orm_mode = True

class TokenListResponse(BaseModel):
    """Schema for paginated token list response."""
    tokens: List[TokenRead]
    total: int = Field(..., description="Total number of tokens")
    page: int = Field(..., description="Current page number")
    per_page: int = Field(..., description="Items per page")
    has_next: bool = Field(..., description="Whether there are more pages")