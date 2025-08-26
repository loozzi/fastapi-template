from sqlalchemy import Column, String, DateTime, Float, ForeignKey, Text
from sqlalchemy.orm import relationship
from sqlalchemy.dialects.postgresql import UUID
from datetime import datetime
from src.models.models.base import Base
import uuid

class TuningHistory(Base):
    __tablename__ = "tuning_history"
    
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    dbms = Column(String(50), nullable=False)
    query = Column(Text, nullable=False)  # shortened text of TuningResult original_sql
    result = Column(Text, nullable=False) # shortened text of TuningResult optimized_sql
    performance = Column(Float, nullable=False)
    file_id = Column(UUID(as_uuid=True), ForeignKey("tuning_files.id"), nullable=False)
    timestamp = Column(DateTime, default=datetime.utcnow, nullable=False)
    
    # Relationships
    tuning_file = relationship("TuningFile", back_populates="history")
    results = relationship("TuningResult", back_populates="tuning_history", cascade="all, delete-orphan")