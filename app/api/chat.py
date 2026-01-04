import uuid
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.schemas.chat import ChatRequest, ChatResponse
from app.db.session import get_db
from app.agent.agent import ChatAgent

router = APIRouter()

import requests


@router.get("/health")
def health_check():
    return {"status": "ok"}


@router.post("/chat", response_model=ChatResponse)
def chat_endpoint(payload: ChatRequest, db: Session = Depends(get_db)):
    session_id = payload.session_id or uuid.uuid4()

    agent = ChatAgent(db)
    response = agent.run(
        session_id=session_id,
        user_message=payload.message,
    )

    return ChatResponse(
        session_id=session_id,
        response=response,
    )


@router.get("/health/ollama")
def ollama_health():
    try:
        response = requests.get("http://ollama:11434")
        return {"ollama": "ok"}
    except Exception:
        return {"ollama": "unavailable"}
