from typing import Any, Optional, List
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from src.db.adapters.settings import (
    SettingsDatabaseDependency, 
    UserPreferencesDatabaseDependency,
    BaseSettingsDatabase,
    BaseUserPreferencesDatabase
)
from src.db.protocols.common import ID
from src.models import Settings, UserPreferences

class SQLAlchemySettingsDatabase(BaseSettingsDatabase[Settings, ID]):
    """SQLAlchemy implementation of settings database operations."""
    
    def __init__(self, session: AsyncSession):
        self.session = session
    
    async def get(self, id: ID) -> Optional[Settings]:
        """Get a setting by id."""
        stmt = select(Settings).where(Settings.id == id)
        result = await self.session.execute(stmt)
        return result.scalar_one_or_none()
    
    async def get_by_key(self, key: str) -> Optional[Settings]:
        """Get a setting by key."""
        stmt = select(Settings).where(Settings.key == key)
        result = await self.session.execute(stmt)
        return result.scalar_one_or_none()
    
    async def get_all(self) -> List[Settings]:
        """Get all settings."""
        stmt = select(Settings).order_by(Settings.key)
        result = await self.session.execute(stmt)
        return list(result.scalars().all())
    
    async def create(self, create_dict: dict[str, Any]) -> Settings:
        """Create a setting."""
        setting = Settings(**create_dict)
        self.session.add(setting)
        await self.session.commit()
        await self.session.refresh(setting)
        return setting
    
    async def update(self, id: ID, update_dict: dict[str, Any]) -> Settings:
        """Update a setting."""
        setting = await self.get(id)
        if not setting:
            raise ValueError(f"Settings with id {id} not found")
        
        for key, value in update_dict.items():
            setattr(setting, key, value)
        
        await self.session.commit()
        await self.session.refresh(setting)
        return setting
    
    async def delete(self, id: ID) -> None:
        """Delete a setting."""
        stmt = delete(Settings).where(Settings.id == id)
        await self.session.execute(stmt)
        await self.session.commit()

class SQLAlchemyUserPreferencesDatabase(BaseUserPreferencesDatabase[UserPreferences, ID]):
    """SQLAlchemy implementation of user preferences database operations."""
    
    def __init__(self, session: AsyncSession):
        self.session = session
    
    async def get(self, id: ID) -> Optional[UserPreferences]:
        """Get a user preference by id."""
        stmt = select(UserPreferences).where(UserPreferences.id == id)
        result = await self.session.execute(stmt)
        return result.scalar_one_or_none()
    
    async def get_by_owner_and_key(self, owner_id: ID, key: str) -> Optional[UserPreferences]:
        """Get a user preference by owner and key."""
        stmt = select(UserPreferences).where(
            and_(UserPreferences.owner_id == owner_id, UserPreferences.key == key)
        )
        result = await self.session.execute(stmt)
        return result.scalar_one_or_none()
    
    async def get_by_owner_id(self, owner_id: ID) -> List[UserPreferences]:
        """Get all preferences for a user."""
        stmt = select(UserPreferences).where(UserPreferences.owner_id == owner_id).order_by(UserPreferences.key)
        result = await self.session.execute(stmt)
        return list(result.scalars().all())
    
    async def create(self, create_dict: dict[str, Any]) -> UserPreferences:
        """Create a user preference."""
        preference = UserPreferences(**create_dict)
        self.session.add(preference)
        await self.session.commit()
        await self.session.refresh(preference)
        return preference
    
    async def update(self, id: ID, update_dict: dict[str, Any]) -> UserPreferences:
        """Update a user preference."""
        preference = await self.get(id)
        if not preference:
            raise ValueError(f"UserPreferences with id {id} not found")
        
        for key, value in update_dict.items():
            setattr(preference, key, value)
        
        await self.session.commit()
        await self.session.refresh(preference)
        return preference
    
    async def delete(self, id: ID) -> None:
        """Delete a user preference."""
        stmt = delete(UserPreferences).where(UserPreferences.id == id)
        await self.session.execute(stmt)
        await self.session.commit()

    
