class FakeOllamaClient:
    def __init__(self):
        self.generate_called_with = None
        self.side_effect = None

    def generate(self, prompt):
        self.generate_called_with = prompt
        if self.side_effect:
            raise self.side_effect
        return "Mocked LLM response"
