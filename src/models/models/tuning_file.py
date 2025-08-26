from sqlalchemy import Column, DateTime, ForeignKey, Text
from sqlalchemy.orm import relationship
from sqlalchemy.dialects.postgresql import UUID
from datetime import datetime
from src.models.models.base import Base
import uuid

class TuningFile(Base):
    __tablename__ = "tuning_files"
    
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    owner_id = Column(UUID(as_uuid=True), ForeignKey("users.id"), nullable=False)
    timestamp = Column(DateTime, default=datetime.utcnow, nullable=False)
    
    # Relationships
    owner = relationship("User", back_populates="tuning_files")
    results = relationship("TuningResult", back_populates="tuning_file", cascade="all, delete-orphan")
    history = relationship("TuningHistory", back_populates="tuning_file", cascade="all, delete-orphan")
    messages = relationship("AIMessage", back_populates="tuning_file", cascade="all, delete-orphan")
    preferences = relationship("TuningFilePreferences", back_populates="tuning_file", cascade="all, delete-orphan", uselist=False)

class TuningFilePreferences(Base):
    __tablename__ = "tuning_file_preferences"
    
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    file_id = Column(UUID(as_uuid=True), ForeignKey("tuning_files.id"), nullable=False)
    timestamp = Column(DateTime, default=datetime.utcnow, nullable=False) # Last update
    file_summary = Column(Text, nullable=False)
    
    # Relationship
    tuning_file = relationship("TuningFile", back_populates="preferences")