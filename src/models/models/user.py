from sqlalchemy import Column, String, DateTime, Boolean
from sqlalchemy.orm import relationship
from sqlalchemy.dialects.postgresql import UUID
from datetime import datetime
from src.models.models.base import Base
from src.utils import generate_id
import uuid

class User(Base):
    __tablename__ = "users"
    
    # Additional fields beyond FastAPI Users defaults
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    username = Column(String(255), nullable=False, index=True, default=generate_id(8))
    name = Column(String(255), nullable=False, index=False)
    email = Column(String(255), nullable=False, unique=True, index=True)
    password_hash = Column(String(255), nullable=False)
    is_active = Column(Boolean, default=True, nullable=False)
    is_admin = Column(Boolean, default=False, nullable=False)
    is_verified = Column(Boolean, default=False, nullable=False)
    image = Column(String(500), nullable=True)
    password_salt = Column(String(255), nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)
    
    # Relationships
    tuning_files = relationship("TuningFile", back_populates="owner", cascade="all, delete-orphan")
    reviews = relationship("TuningResultReview", back_populates="owner", cascade="all, delete-orphan")
    tokens = relationship("Token", back_populates="owner", cascade="all, delete-orphan")
    preferences = relationship("UserPreferences", back_populates="owner", cascade="all, delete-orphan")
