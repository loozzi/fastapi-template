# src/models/api_schemas/auth_schemas.py
from pydantic import BaseModel, Field
from datetime import datetime
from typing import Optional
from .user_schemas import UserRead

class UserLoginResponse(BaseModel):
    """Schema for login response."""
    user: UserRead
    access_token: str = Field(..., description="JWT access token")
    token_type: str = Field(default="bearer", description="Token type")

class TokenValidationResponse(BaseModel):
    """Schema for token validation response."""
    valid: bool = Field(..., description="Whether the token is valid")
    user: Optional[UserRead] = Field(None, description="User associated with the token")
    expires_at: Optional[datetime] = Field(None, description="Token expiration time")