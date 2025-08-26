from sqlalchemy import Column, Text, DateTime, ForeignKey, Enum
from sqlalchemy.orm import relationship
from sqlalchemy.dialects.postgresql import UUID
from datetime import datetime
from src.models.models.base import Base
from src.models.common import MessageType
import uuid

class AIMessage(Base):
    __tablename__ = "ai_messages"
    
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    type = Column(Enum(MessageType), nullable=False)
    content = Column(Text, nullable=False)
    timestamp = Column(DateTime, default=datetime.utcnow, nullable=False)
    file_id = Column(UUID(as_uuid=True), ForeignKey("tuning_files.id"), nullable=False)
    
    # Relationship
    tuning_file = relationship("TuningFile", back_populates="messages")