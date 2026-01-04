from typing import List
from app.db.models import ChatMessage


class PromptBuilder:
    def build(
        self,
        intent: str,
        history: List[ChatMessage],
        user_message: str,
    ) -> str:
        
        MAX_PROMPT_CHARS = 4000

        system_prompt = (
            "You are a helpful assistant. "
            "Answer clearly and concisely in English."
        )

        intent_prompt = f"User intent: {intent}\n"

        memory_prompt = ""
        for msg in history:
            memory_prompt += (
                f"User: {msg.user_message}\n"
                f"Assistant: {msg.llm_response}\n"
            )

        final_prompt = (
            f"{system_prompt}\n\n"
            f"{intent_prompt}\n"
            f"{memory_prompt}\n"
            f"User: {user_message}\n"
            f"Assistant:"
        )
        
        prompt = final_prompt[:MAX_PROMPT_CHARS]
        return prompt
