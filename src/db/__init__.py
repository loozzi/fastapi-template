from src.db.protocols.user import UserProtocol, U
from src.db.protocols.token import TokenProtocol, T
from src.db.protocols.ai_message import AIMessageProtocol, AIM
from src.db.protocols.tuning_result import TuningResultProtocol, TR
from src.db.protocols.tuning_history import TuningHistoryProtocol, TH
from src.db.protocols.tuning_file import TuningFileProtocol, TF, TuningFilePreferencesProtocol, TFP
from src.db.protocols.tuning_result_review import TuningResultReviewProtocol, TRR
from src.db.protocols.settings import SettingsProtocol, S, UserPreferencesProtocol, UP
from src.db.protocols.common import (
    ID,
    MessageTypeProtocol,
    RatingTypeProtocol,
    SettingDataTypeProtocol
)

from src.db.adapters.user import BaseUserDatabase, UserDatabaseDependency
from src.db.adapters.token import BaseTokenDatabase, TokenDatabaseDependency
from src.db.adapters.ai_message import BaseAIMessageDatabase, AIMessageDatabaseDependency
from src.db.adapters.tuning_result import BaseTuningResultDatabase, TuningResultDatabaseDependency
from src.db.adapters.tuning_history import BaseTuningHistoryDatabase, TuningHistoryDatabaseDependency
from src.db.adapters.tuning_file import BaseTuningFileDatabase, TuningFileDatabaseDependency, BaseTuningFilePreferencesDatabase, TuningFilePreferencesDatabaseDependency
from src.db.adapters.tuning_result_review import BaseTuningResultReviewDatabase, TuningResultReviewDatabaseDependency
from src.db.adapters.settings import BaseSettingsDatabase, SettingsDatabaseDependency, BaseUserPreferencesDatabase, UserPreferencesDatabaseDependency

from src.db.implementations.user import SQLAlchemyUserDatabase
from src.db.implementations.token import SQLAlchemyTokenDatabase
from src.db.implementations.ai_message import SQLAlchemyAIMessageDatabase
from src.db.implementations.tuning_result import SQLAlchemyTuningResultDatabase
from src.db.implementations.tuning_history import SQLAlchemyTuningHistoryDatabase
from src.db.implementations.tuning_file import SQLAlchemyTuningFileDatabase, SQLAlchemyTuningFilePreferencesDatabase
from src.db.implementations.tuning_result_review import SQLAlchemyTuningResultReviewDatabase
from src.db.implementations.settings import SQLAlchemySettingsDatabase, SQLAlchemyUserPreferencesDatabase


# src/db/__init__.py

# Setup imports
from src.db.setup import (
    engine,
    async_session_maker,
    create_db_and_tables,
    drop_db_and_tables,
    get_async_session,
    get_user_db,
    init_db,
    close_db,
    check_db_health
)


__all__ = [
    # Common protocols
    "ID",
    "MessageTypeProtocol",
    "RatingTypeProtocol", 
    "SettingDataTypeProtocol",
    # Protocols
    "UserProtocol",
    "TokenProtocol",
    "AIMessageProtocol",
    "TuningResultProtocol",
    "TuningHistoryProtocol",
    "TuningFileProtocol",
    "TuningFilePreferencesProtocol",
    "TuningResultReviewProtocol",
    "SettingsProtocol",
    "UserPreferencesProtocol",
    "U",
    "T",
    "AIM",
    "TR", 
    "TH",
    "TF",
    "TFP",
    "TRR",
    "S",
    "UP",
    # Adapters
    "BaseUserDatabase",
    "BaseTokenDatabase",
    "BaseAIMessageDatabase",
    "BaseTuningResultDatabase",
    "BaseTuningHistoryDatabase",
    "BaseTuningFileDatabase",
    "BaseTuningFilePreferencesDatabase",
    "BaseTuningResultReviewDatabase",
    "BaseSettingsDatabase",
    "BaseUserPreferencesDatabase",
    "UserDatabaseDependency",
    "TokenDatabaseDependency",
    "AIMessageDatabaseDependency",
    "TuningResultDatabaseDependency",
    "TuningHistoryDatabaseDependency",
    "TuningFileDatabaseDependency",
    "TuningFilePreferencesDatabaseDependency",
    "TuningResultReviewDatabaseDependency",
    "SettingsDatabaseDependency",
    "UserPreferencesDatabaseDependency",
    # Implementations
    "SQLAlchemyUserDatabase",
    "SQLAlchemyTokenDatabase",
    "SQLAlchemyAIMessageDatabase",
    "SQLAlchemyTuningResultDatabase",
    "SQLAlchemyTuningHistoryDatabase",
    "SQLAlchemyTuningFileDatabase",
    "SQLAlchemyTuningFilePreferencesDatabase",
    "SQLAlchemyTuningResultReviewDatabase",
    "SQLAlchemySettingsDatabase",
    "SQLAlchemyUserPreferencesDatabase",
    # Setup exports
    "engine",
    "async_session_maker",
    "create_db_and_tables",
    "drop_db_and_tables",
    "get_async_session",
    "get_user_db",
    "init_db",
    "close_db",
    "check_db_health"
]
