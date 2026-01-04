import requests


class OllamaClient:
    def __init__(self, model: str = "phi3:mini"):
        self.model = model
        self.url = "http://ollama:11434/api/generate"

    def generate(self, prompt: str) -> str:
        payload = {
            "model": self.model,
            "prompt": prompt,
            "stream": False,
        }

        try:
            response = requests.post(
                self.url,
                json=payload,
                timeout=120,
            )
            response.raise_for_status()
        except requests.RequestException as exc:
            raise RuntimeError(f"Ollama request failed: {exc}")

        data = response.json()
        return data.get("response", "")
