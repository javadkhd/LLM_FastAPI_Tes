import uuid
import pytest
from tests.mocks.fake_ollama import FakeOllamaClient
from tests.mocks.fake_memory import FakeMemoryTool

def test_agent_returns_response(agent):
    session_id = uuid.uuid4()
    user_message = "Hello"

    response = agent.run(session_id, user_message)
    assert response == "Mocked LLM response"

def test_agent_keeps_session(agent):
    session_id = uuid.uuid4()
    r1 = agent.run(session_id, "Hi")
    r2 = agent.run(session_id, "Next message")
    assert r1 == r2 == "Mocked LLM response"

def test_agent_saves_to_memory(agent, fake_memory):
    session_id = uuid.uuid4()
    agent.run(session_id, "Hello")
    assert len(fake_memory.saved_messages) > 0

def test_agent_pipeline(agent, fake_memory):
    session_id = uuid.uuid4()
    agent.run(session_id, "Explain FastAPI")
    assert fake_memory.saved_messages 

def test_agent_llm_failure(agent, fake_ollama):
    fake_ollama.side_effect = RuntimeError("LLM down")
    session_id = uuid.uuid4()
    response = agent.run(session_id, "Hello")
    assert response == "Sorry, the language model is currently unavailable."
