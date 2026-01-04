from typing import List
from uuid import UUID

from sqlalchemy.orm import Session
from sqlalchemy import select

from app.db.models import ChatMessage


class SessionMemory:
    def __init__(self, db: Session):
        self.db = db

    def load_messages(self, session_id: UUID, limit: int = 5) -> List[ChatMessage]:
        stmt = (
            select(ChatMessage)
            .where(ChatMessage.session_id == session_id)
            .order_by(ChatMessage.created_at.desc())
            .limit(limit)
        )

        results = self.db.execute(stmt).scalars().all()
        return list(reversed(results)) 

    def save_message(
        self,
        session_id: UUID,
        user_message: str,
        llm_response: str,
    ) -> None:
        record = ChatMessage(
            session_id=session_id,
            user_message=user_message,
            llm_response=llm_response,
        )

        self.db.add(record)
        self.db.commit()
