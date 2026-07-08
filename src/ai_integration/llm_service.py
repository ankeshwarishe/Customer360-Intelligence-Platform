"""
Enterprise LLM Service
Provider Independent
"""

from abc import ABC, abstractmethod


class BaseLLM(ABC):

    @abstractmethod
    def generate(self, prompt: str) -> str:
        pass


class MockLLM(BaseLLM):
    """
    Used for development before connecting
    a real LLM.
    """

    def generate(self, prompt: str) -> str:

        return (
            "=====================================\n"
            "AI Executive Copilot\n"
            "=====================================\n\n"
            "Prompt Received:\n\n"
            f"{prompt}\n\n"
            "Real LLM integration pending."
        )


class LLMService:

    def __init__(self, provider: BaseLLM | None = None):

        self.provider = provider or MockLLM()

    def ask(self, prompt: str) -> str:

        return self.provider.generate(prompt)