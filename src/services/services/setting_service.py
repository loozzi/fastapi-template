# src/services/services/settings_service.py

from typing import Optional, List
from uuid import UUID
from src.services.services.base_service import BaseService, NotFoundError, ConflictError
from src.models import api_schemas
from src.db.adapters.settings import SettingsDatabaseDependency, UserPreferencesDatabaseDependency
from src.models.models.settings import Settings, UserPreferences


class SettingsService(BaseService[api_schemas.SettingsRead, api_schemas.SettingsCreate, api_schemas.SettingsUpdate, UUID]):
    
    def __init__(self, settings_db: SettingsDatabaseDependency[Settings, UUID]):
        self.settings_db = settings_db
    
    async def get_by_id(self, id: UUID) -> Optional[api_schemas.SettingsRead]:
        setting = await self.settings_db.get(id)
        if not setting:
            return None
        return api_schemas.SettingsRead.model_validate(setting)
    
    async def get_by_key(self, key: str) -> Optional[api_schemas.SettingsRead]:
        setting = await self.settings_db.get_by_key(key)
        if not setting:
            return None
        return api_schemas.SettingsRead.model_validate(setting)
    
    async def get_all(self) -> List[api_schemas.SettingsRead]:
        settings = await self.settings_db.get_all()
        return [api_schemas.SettingsRead.model_validate(setting) for setting in settings]
    
    async def create(self, create_data: api_schemas.SettingsCreate) -> api_schemas.SettingsRead:
        existing = await self.settings_db.get_by_key(create_data.key)
        if existing:
            raise ConflictError(f"Setting with key '{create_data.key}' already exists")
        
        create_dict = create_data.model_dump()
        setting = await self.settings_db.create(create_dict)
        return api_schemas.SettingsRead.model_validate(setting)
    
    async def update(self, id: UUID, update_data: api_schemas.SettingsUpdate) -> api_schemas.SettingsRead:
        existing = await self.settings_db.get(id)
        if not existing:
            raise NotFoundError(f"Setting with id {id} not found")
        
        if update_data.key and update_data.key != existing.key:
            key_exists = await self.settings_db.get_by_key(update_data.key)
            if key_exists and key_exists.id != id:
                raise ConflictError(f"Setting with key '{update_data.key}' already exists")
        
        update_dict = update_data.model_dump(exclude_unset=True)
        setting = await self.settings_db.update(id, update_dict)
        return api_schemas.SettingsRead.model_validate(setting)
    
    async def delete(self, id: UUID) -> bool:
        existing = await self.settings_db.get(id)
        if not existing:
            return False
        
        await self.settings_db.delete(id)
        return True
    
    async def insert_by_key(self, key: str, value: str, data_type: str) -> api_schemas.SettingsRead:
        existing = await self.settings_db.get_by_key(key)
        
        if existing:
            update_data = api_schemas.SettingsUpdate(key=key, value=value)
            return await self.update(existing.id, update_data)
        else:
            create_data = api_schemas.SettingsCreate(key=key, value=value, data_type=data_type)
            return await self.create(create_data)


class UserPreferencesService(BaseService[api_schemas.UserPreferencesRead, api_schemas.UserPreferencesCreate, api_schemas.UserPreferencesUpdate, UUID]):
    
    def __init__(self, user_preferences_db: UserPreferencesDatabaseDependency[UserPreferences, UUID]):
        self.user_preferences_db = user_preferences_db
    
    async def get_by_id(self, id: UUID) -> Optional[api_schemas.UserPreferencesRead]:
        preference = await self.user_preferences_db.get(id)
        if not preference:
            return None
        return api_schemas.UserPreferencesRead.model_validate(preference)
    
    async def get_by_owner_and_key(self, owner_id: UUID, key: str) -> Optional[api_schemas.UserPreferencesRead]:
        preference = await self.user_preferences_db.get_by_owner_and_key(owner_id, key)
        if not preference:
            return None
        return api_schemas.UserPreferencesRead.model_validate(preference)
    
    async def get_by_owner_id(self, owner_id: UUID) -> List[api_schemas.UserPreferencesRead]:
        preferences = await self.user_preferences_db.get_by_owner_id(owner_id)
        return [api_schemas.UserPreferencesRead.model_validate(pref) for pref in preferences]
    
    async def create(self, create_data: api_schemas.UserPreferencesCreate) -> api_schemas.UserPreferencesRead:
        # Check if preference already exists for this user and key
        existing = await self.user_preferences_db.get_by_owner_and_key(
            create_data.owner_id, create_data.key
        )
        if existing:
            raise ConflictError(f"Preference with key '{create_data.key}' already exists for user {create_data.owner_id}")
        
        create_dict = create_data.model_dump()
        preference = await self.user_preferences_db.create(create_dict)
        return api_schemas.UserPreferencesRead.model_validate(preference)
    
    async def update(self, id: UUID, update_data: api_schemas.UserPreferencesUpdate) -> api_schemas.UserPreferencesRead:
        existing = await self.user_preferences_db.get(id)
        if not existing:
            raise NotFoundError(f"User preference with id {id} not found")
        
        if update_data.key and update_data.key != existing.key:
            key_exists = await self.user_preferences_db.get_by_owner_and_key(
                existing.owner_id, update_data.key
            )
            if key_exists and key_exists.id != id:
                raise ConflictError(f"Preference with key '{update_data.key}' already exists for this user")
        
        update_dict = update_data.model_dump(exclude_unset=True)
        preference = await self.user_preferences_db.update(id, update_dict)
        return api_schemas.UserPreferencesRead.model_validate(preference)
    
    async def delete(self, id: UUID) -> bool:
        existing = await self.user_preferences_db.get(id)
        if not existing:
            return False
        
        await self.user_preferences_db.delete(id)
        return True
    
    async def upsert_by_owner_and_key(
        self, 
        owner_id: UUID, 
        key: str, 
        value: str, 
        data_type: str
    ) -> api_schemas.UserPreferencesRead:
        existing = await self.user_preferences_db.get_by_owner_and_key(owner_id, key)
        
        if existing:
            update_data = api_schemas.UserPreferencesUpdate(key=key, value=value)
            return await self.update(existing.id, update_data)
        else:
            create_data = api_schemas.UserPreferencesCreate(
                owner_id=owner_id, 
                key=key, 
                value=value, 
                data_type=data_type
            )
            return await self.create(create_data)
    
    async def delete_by_owner_and_key(self, owner_id: UUID, key: str) -> bool:
        existing = await self.user_preferences_db.get_by_owner_and_key(owner_id, key)
        if not existing:
            return False
        
        return await self.delete(existing.id)