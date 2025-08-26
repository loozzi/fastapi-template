from typing import Any, Optional, List
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, delete
from src.db.adapters.tuning_file import (
    TuningFileDatabaseDependency, 
    TuningFilePreferencesDatabaseDependency, 
    BaseTuningFileDatabase,
    BaseTuningFilePreferencesDatabase
)
from src.db.protocols.common import ID
from src.models import TuningFile, TuningFilePreferences

class SQLAlchemyTuningFileDatabase(BaseTuningFileDatabase[TuningFile, ID]):
    """SQLAlchemy implementation of tuning file database operations."""
    
    def __init__(self, session: AsyncSession):
        self.session = session
    
    async def get(self, id: ID) -> Optional[TuningFile]:
        """Get a single tuning file by id."""
        stmt = select(TuningFile).where(TuningFile.id == id)
        result = await self.session.execute(stmt)
        return result.scalar_one_or_none()
    
    async def get_by_owner_id(self, owner_id: ID) -> List[TuningFile]:
        """Get all files for an owner."""
        stmt = select(TuningFile).where(TuningFile.owner_id == owner_id).order_by(TuningFile.timestamp.desc())
        result = await self.session.execute(stmt)
        return list(result.scalars().all())
    
    async def create(self, create_dict: dict[str, Any]) -> TuningFile:
        """Create a tuning file."""
        tuning_file = TuningFile(**create_dict)
        self.session.add(tuning_file)
        await self.session.commit()
        await self.session.refresh(tuning_file)
        return tuning_file
    
    async def update(self, id: ID, update_dict: dict[str, Any]) -> TuningFile:
        """Update a tuning file."""
        tuning_file = await self.get(id)
        if not tuning_file:
            raise ValueError(f"TuningFile with id {id} not found")
        
        for key, value in update_dict.items():
            setattr(tuning_file, key, value)
        
        await self.session.commit()
        await self.session.refresh(tuning_file)
        return tuning_file
    
    async def delete(self, id: ID) -> None:
        """Delete a tuning file."""
        stmt = delete(TuningFile).where(TuningFile.id == id)
        await self.session.execute(stmt)
        await self.session.commit()

class SQLAlchemyTuningFilePreferencesDatabase(BaseTuningFilePreferencesDatabase[TuningFilePreferences, ID]):
    """SQLAlchemy implementation of tuning file preferences database operations."""
    
    def __init__(self, session: AsyncSession):
        self.session = session
    
    async def get(self, id: ID) -> Optional[TuningFilePreferences]:
        """Get preferences by id."""
        stmt = select(TuningFilePreferences).where(TuningFilePreferences.id == id)
        result = await self.session.execute(stmt)
        return result.scalar_one_or_none()
    
    async def get_by_file_id(self, file_id: ID) -> Optional[TuningFilePreferences]:
        """Get preferences for a file."""
        stmt = select(TuningFilePreferences).where(TuningFilePreferences.file_id == file_id)
        result = await self.session.execute(stmt)
        return result.scalar_one_or_none()
    
    async def create(self, create_dict: dict[str, Any]) -> TuningFilePreferences:
        """Create file preferences."""
        preferences = TuningFilePreferences(**create_dict)
        self.session.add(preferences)
        await self.session.commit()
        await self.session.refresh(preferences)
        return preferences
    
    async def update(self, id: ID, update_dict: dict[str, Any]) -> TuningFilePreferences:
        """Update file preferences."""
        preferences = await self.get(id)
        if not preferences:
            raise ValueError(f"TuningFilePreferences with id {id} not found")
        
        for key, value in update_dict.items():
            setattr(preferences, key, value)
        
        await self.session.commit()
        await self.session.refresh(preferences)
        return preferences
    
    async def delete(self, id: ID) -> None:
        """Delete file preferences."""
        stmt = delete(TuningFilePreferences).where(TuningFilePreferences.id == id)
        await self.session.execute(stmt)
        await self.session.commit()
