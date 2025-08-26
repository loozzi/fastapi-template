from sqlalchemy import Column, String, DateTime, Text, Enum, ForeignKey, UniqueConstraint, Boolean
from sqlalchemy.orm import relationship
from sqlalchemy.dialects.postgresql import UUID
from datetime import datetime
from src.models.models.base import Base
from src.models.common import SettingDataType
import uuid

class Settings(Base):
    __tablename__ = "settings"
    
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    key = Column(String(50), nullable=False, unique=True)
    value = Column(Text, nullable=False)
    data_type = Column(Enum(SettingDataType), nullable=False)
    timestamp = Column(DateTime, default=datetime.utcnow, nullable=False)   # Last update

class UserPreferences(Base):
    __tablename__ = "user_preferences"
    
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    owner_id = Column(UUID(as_uuid=True), ForeignKey("users.id"), nullable=False)
    key = Column(String(50), nullable=False)
    value = Column(Text, nullable=False)
    data_type = Column(Enum(SettingDataType), nullable=False)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Relationship
    owner = relationship("User", back_populates="preferences")
    
    __table_args__ = (UniqueConstraint('owner_id', 'key'),)