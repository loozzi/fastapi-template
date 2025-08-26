from sqlalchemy import Column, String, DateTime, Float, ForeignKey, Text, Enum
from sqlalchemy.orm import relationship
from sqlalchemy.dialects.postgresql import UUID, ARRAY
from datetime import datetime
from src.models.models.base import Base
from src.models.common import RatingType
import uuid

class TuningResult(Base):
    __tablename__ = "tuning_results"
    
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    original_sql = Column(Text, nullable=False) 
    optimized_sql = Column(Text, nullable=False) 
    dbms = Column(String(50), nullable=False)
    execution_time_before = Column(Float, nullable=False) 
    execution_time_after = Column(Float, nullable=False)  
    improvements = Column(ARRAY(String), nullable=True) 
    attachments = Column(ARRAY(String), nullable=True)  
    timestamp = Column(DateTime, default=datetime.utcnow, nullable=False)
    
    # Foreign key to TuningHistory
    history_id = Column(UUID(as_uuid=True), ForeignKey("tuning_history.id"), nullable=False)
    
    # Foreign key to TuningFile
    file_id = Column(UUID(as_uuid=True), ForeignKey("tuning_files.id"), nullable=False)
    
    # Relationships
    tuning_history = relationship("TuningHistory", back_populates="results")
    tuning_file = relationship("TuningFile", back_populates="results")
    reviews = relationship("TuningResultReview", back_populates="tuning_result", cascade="all, delete-orphan")

class TuningResultReview(Base):
    __tablename__ = "tuning_result_reviews"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    user_rating = Column(Enum(RatingType), nullable=False)
    feedback = Column(Text, nullable=True)
    timestamp = Column(DateTime, default=datetime.utcnow, nullable=False)
    
    # Foreign key to TuningResult
    result_id = Column(UUID(as_uuid=True), ForeignKey("tuning_results.id"), nullable=False)
    
    # Foreign key to User
    owner_id = Column(UUID(as_uuid=True), ForeignKey("users.id"), nullable=False)
    
    # Relationships
    tuning_result = relationship("TuningResult", back_populates="reviews")
    owner = relationship("User", back_populates="reviews")
