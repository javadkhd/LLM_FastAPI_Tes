from uuid import UUID

from sqlalchemy.orm import Session

from app.agent.analyzer import QuestionAnalyzer
from app.agent.prompt_builder import PromptBuilder
from app.tools.memory import SessionMemory
from app.tools.ollama import OllamaClient


class ChatAgent:
    def __init__(self, db: Session):
        self.db = db
        self.analyzer = QuestionAnalyzer()
        self.prompt_builder = PromptBuilder()
        self.memory = SessionMemory(db)
        self.llm = OllamaClient()


    def run(self, session_id: UUID, user_message: str) -> str:
        intent = self.analyzer.analyze(user_message)
        
        history = self.memory.load_messages(session_id)

        prompt = self.prompt_builder.build(
            intent=intent,
            history=history,
            user_message=user_message,
        )

        try:
            response = self.llm.generate(prompt)
        except RuntimeError:
            response = "Sorry, the language model is currently unavailable."

        self.memory.save_message(
            session_id=session_id,
            user_message=user_message,
            llm_response=response,
        )


        return response
