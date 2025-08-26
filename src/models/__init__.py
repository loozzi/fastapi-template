from src.models.common import MessageType, RatingType, SettingDataType

# Import all models
from src.models.models.base import Base
from src.models.models.user import User
from src.models.models.token import Token
from src.models.models.tuning_file import TuningFile, TuningFilePreferences
from src.models.models.ai_messages import AIMessage
from src.models.models.tuning_result import TuningResult, TuningResultReview
from src.models.models.tuning_history import TuningHistory
from src.models.models.settings import Settings, UserPreferences

# Import all API schemas
from src.models.api_schemas.base import CreateUpdateDictModel
from src.models.api_schemas.user_schemas import (
    UserBase,
    UserCreate,
    UserUpdate,
    UserPasswordUpdate,
    UserRead,
    UserReadWithTokens,
    UserListResponse
)
from src.models.api_schemas.token_schemas import (
    TokenBase,
    TokenCreate,
    TokenRead,
    TokenReadWithOwner,
    TokenListResponse
)
from src.models.api_schemas.auth_schemas import (
    UserLoginResponse,
    TokenValidationResponse
)

from src.models.api_schemas.setting_schemas import (
    SettingsBase,
    UserPreferencesBase,
    SettingsCreate,
    UserPreferencesCreate,
    SettingsUpdate,
    UserPreferencesUpdate,
    SettingsRead,
    UserPreferencesRead,
    UserPreferencesReadWithOwner,
    SettingsListResponse,
    UserPreferencesListResponse
)

# Import utility functions
from src.models.api_schemas.pydantic_compat import (
    model_dump,
    model_validate,
    PYDANTIC_V2,
    SCHEMA
)

# Resolve forward references
from src.models.api_schemas.user_schemas import UserReadWithTokens
from src.models.api_schemas.token_schemas import TokenReadWithOwner

# Forward reference resolution
UserReadWithTokens.model_rebuild()
TokenReadWithOwner.model_rebuild()
UserPreferencesReadWithOwner.model_rebuild()

class APISchemas:
    # Base classes
    CreateUpdateDictModel = CreateUpdateDictModel
    
    # User schemas
    UserBase = UserBase
    UserCreate = UserCreate
    UserUpdate = UserUpdate
    UserPasswordUpdate = UserPasswordUpdate
    UserRead = UserRead
    UserReadWithTokens = UserReadWithTokens
    
    # Token schemas
    TokenBase = TokenBase
    TokenCreate = TokenCreate
    TokenRead = TokenRead
    TokenReadWithOwner = TokenReadWithOwner
    
    # Authentication schemas
    UserLoginResponse = UserLoginResponse
    TokenValidationResponse = TokenValidationResponse

    # Setting schemas
    SettingsBase = SettingsBase
    UserPreferencesBase = UserPreferencesBase
    SettingsCreate = SettingsCreate
    UserPreferencesCreate = UserPreferencesCreate
    SettingsUpdate = SettingsUpdate
    UserPreferencesUpdate = UserPreferencesUpdate
    SettingsRead = SettingsRead
    UserPreferencesRead = UserPreferencesRead
    UserPreferencesReadWithOwner = UserPreferencesReadWithOwner

    
    # List response schemas
    UserListResponse = UserListResponse
    TokenListResponse = TokenListResponse
    SettingsListResponse = SettingsListResponse
    UserPreferencesListResponse = UserPreferencesListResponse

api_schemas = APISchemas()

__all__ = [
    # Base
    "Base",
    
    # Enums
    "MessageType",
    "RatingType", 
    "SettingDataType",
    
    # Models
    "User",
    "Token",
    "TuningFile",
    "TuningFilePreferences",
    "AIMessage",
    "TuningResult",
    "TuningResultReview",
    "TuningHistory",
    "Settings",
    "UserPreferences",
    
    # API Schemas dictionary
    "api_schemas",
    
    # Utility functions and constants
    "model_dump",
    "model_validate",
    "PYDANTIC_V2",
    "SCHEMA"
]