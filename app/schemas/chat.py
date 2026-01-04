from uuid import UUID
from typing import Optional

from pydantic import BaseModel


class ChatRequest(BaseModel):
    message: str
    session_id: Optional[UUID] = None
    # tone: Optional[str] = 'neutral'


class ChatResponse(BaseModel):
    session_id: UUID
    response: str
