import uuid
from datetime import datetime

from sqlalchemy import Column, Text, DateTime
from sqlalchemy.dialects.postgresql import UUID

from app.db.base import Base


class ChatMessage(Base):
    __tablename__ = "chat_messages"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    session_id = Column(UUID(as_uuid=True), index=True, nullable=False)
    user_message = Column(Text, nullable=False)
    llm_response = Column(Text, nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)
