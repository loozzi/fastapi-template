from sqlalchemy import Column, String, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from sqlalchemy.dialects.postgresql import UUID
from datetime import datetime
from src.models.models.base import Base
from src.utils import default_expiration
from src.config import settings
import uuid

config = settings.get_all()

class Token(Base):
    __tablename__ = "tokens"
    
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    token = Column(String, nullable=False)
    owner_id = Column(UUID(as_uuid=True), ForeignKey("users.id"), nullable=False)
    timestamp = Column(DateTime, default=datetime.utcnow, nullable=False)
    expiration = Column(DateTime, default=lambda: default_expiration(config.token_default_exp), nullable=False)

    # Relationships
    owner = relationship("User", back_populates="tokens")