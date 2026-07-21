from providers.base import LLMProvider


class MockProvider(LLMProvider):
    def generate(self, prompt: str) -> str:
        return "Mock response: I am running locally without an LLM backend configured."
