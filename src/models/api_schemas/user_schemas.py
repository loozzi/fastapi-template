from pydantic import BaseModel, ConfigDict, Field, EmailStr
from datetime import datetime
from typing import Optional, List
from uuid import UUID
from src.models.api_schemas.base import CreateUpdateDictModel
from src.models.api_schemas.pydantic_compat import PYDANTIC_V2

class UserBase(CreateUpdateDictModel):
    """Base user schema with common fields."""
    username: str = Field(..., min_length=1, max_length=255, description="Unique username")
    name: str = Field(..., min_length=1, max_length=255, description="User's display name")
    email: EmailStr = Field(..., description="User's email address")
    image: Optional[str] = Field(None, max_length=500, description="Profile image URL")

class UserCreate(CreateUpdateDictModel):
    """Schema for creating a new user."""
    username: str = Field(..., min_length=1, max_length=255, description="Unique username")
    name: str = Field(..., min_length=1, max_length=255, description="User's display name")
    email: EmailStr = Field(..., description="User's email address")
    password: str = Field(..., min_length=8, description="User's password")
    image: Optional[str] = Field(None, max_length=500, description="Profile image URL")
    is_admin: Optional[bool] = Field(False, description="Admin privileges flag")
    is_verified: Optional[bool] = Field(False, description="Email verification status")

class UserUpdate(CreateUpdateDictModel):
    """Schema for updating user information."""
    username: Optional[str] = Field(None, min_length=1, max_length=255)
    name: Optional[str] = Field(None, min_length=1, max_length=255)
    email: Optional[EmailStr] = None
    image: Optional[str] = Field(None, max_length=500)
    is_active: Optional[bool] = None
    is_admin: Optional[bool] = None
    is_verified: Optional[bool] = None

class UserPasswordUpdate(BaseModel):
    """Schema for updating user password."""
    is_success: bool

class UserRead(UserBase):
    """Schema for reading user information (public view)."""
    id: UUID
    is_active: bool
    is_admin: bool
    is_verified: bool
    created_at: datetime
    
    if PYDANTIC_V2:  # pragma: no cover
        model_config = ConfigDict(from_attributes=True)
    else:  # pragma: no cover
        class Config:
            orm_mode = True

class UserReadWithTokens(UserRead):
    """Schema for reading user with their tokens (admin/self view)."""
    tokens: List["TokenRead"] = Field(default_factory=list)
    
    if PYDANTIC_V2:  # pragma: no cover
        model_config = ConfigDict(from_attributes=True)
    else:  # pragma: no cover
        class Config:
            orm_mode = True

class UserListResponse(BaseModel):
    """Schema for paginated user list response."""
    users: List[UserRead]
    total: int = Field(..., description="Total number of users")
    page: int = Field(..., description="Current page number")
    per_page: int = Field(..., description="Items per page")
    has_next: bool = Field(..., description="Whether there are more pages")