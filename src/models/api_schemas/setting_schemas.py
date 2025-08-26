from pydantic import BaseModel, ConfigDict, Field
from datetime import datetime
from typing import Optional, List, Any
from uuid import UUID
from src.models.api_schemas.base import CreateUpdateDictModel
from src.models.api_schemas.pydantic_compat import PYDANTIC_V2
from src.models.common import SettingDataType


# Base schemas
class SettingsBase(CreateUpdateDictModel):
    """Base settings schema."""
    pass


class UserPreferencesBase(CreateUpdateDictModel):
    """Base user preferences schema."""
    pass


# Create schemas
class SettingsCreate(CreateUpdateDictModel):
    """Schema for creating a new setting."""
    key: str = Field(..., description="Setting key", max_length=50)
    value: str = Field(..., description="Setting value")
    data_type: SettingDataType = Field(..., description="Data type of the setting value")


class UserPreferencesCreate(CreateUpdateDictModel):
    """Schema for creating a new user preference."""
    owner_id: UUID = Field(..., description="ID of the preference owner")
    key: str = Field(..., description="Preference key", max_length=50)
    value: str = Field(..., description="Preference value")
    data_type: SettingDataType = Field(..., description="Data type of the preference value")


# Update schemas
class SettingsUpdate(CreateUpdateDictModel):
    """Schema for updating a setting."""
    key: str = Field(..., description="Preference key", max_length=50)
    value: Optional[str] = Field(None, description="Setting value")


class UserPreferencesUpdate(CreateUpdateDictModel):
    """Schema for updating a user preference."""
    key: str = Field(..., description="Preference key", max_length=50)
    value: Optional[str] = Field(None, description="Preference value")


# Read schemas
class SettingsRead(SettingsBase):
    """Schema for reading setting information."""
    id: UUID
    key: str
    value: str
    data_type: SettingDataType
    timestamp: datetime

    if PYDANTIC_V2:  # pragma: no cover
        model_config = ConfigDict(from_attributes=True)
    else:  # pragma: no cover
        class Config:
            orm_mode = True


class UserPreferencesRead(UserPreferencesBase):
    """Schema for reading user preference information."""
    id: UUID
    owner_id: UUID
    key: str
    value: str
    data_type: SettingDataType
    updated_at: datetime

    if PYDANTIC_V2:  # pragma: no cover
        model_config = ConfigDict(from_attributes=True)
    else:  # pragma: no cover
        class Config:
            orm_mode = True


class UserPreferencesReadWithOwner(UserPreferencesRead):
    """Schema for reading user preference with owner information."""
    owner: "UserRead"

    if PYDANTIC_V2:  # pragma: no cover
        model_config = ConfigDict(from_attributes=True)
    else:  # pragma: no cover
        class Config:
            orm_mode = True


# List response schemas
class SettingsListResponse(BaseModel):
    """Schema for paginated settings list response."""
    settings: List[SettingsRead]


class UserPreferencesListResponse(BaseModel):
    """Schema for paginated user preferences list response."""
    preferences: List[UserPreferencesRead]
