import pytest
from fastapi.testclient import TestClient
from unittest.mock import patch

from app.main import app
from app.agent.agent import ChatAgent
from tests.mocks.fake_ollama import FakeOllamaClient
from tests.mocks.fake_memory import FakeMemoryTool


@pytest.fixture
def fake_ollama():
    return FakeOllamaClient()


@pytest.fixture
def fake_memory():
    return FakeMemoryTool()


@pytest.fixture
def agent(fake_ollama, fake_memory):
    from app.agent.agent import OllamaClient, SessionMemory
    from sqlalchemy.orm import Session

    fake_db = Session  # placeholder DB session

    with patch.object(OllamaClient, "__init__", lambda self: None), \
         patch.object(OllamaClient, "generate", fake_ollama.generate), \
         patch.object(SessionMemory, "__init__", lambda self, db: None), \
         patch.object(SessionMemory, "load_messages", fake_memory.load_messages), \
         patch.object(SessionMemory, "save_message", fake_memory.save_message):
        yield ChatAgent(db=fake_db)


@pytest.fixture
def client():
    with TestClient(app) as client:
        yield client
