class QuestionAnalyzer:
    def analyze(self, message: str) -> str:
        message = message.lower()

        if message.startswith("how") or message.startswith("what"):
            return "question"
        if message.startswith("explain"):
            return "explanation"
        if message.startswith("why"):
            return "reasoning"

        return "general"
