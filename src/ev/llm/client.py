from abc import ABC, abstractmethod


class LLMClient(ABC):
    """Abstract interface for E.V.'s language model."""

    @abstractmethod
    def generate_response(self, prompt: str) -> str:
        """Generate a response from the language model."""
        raise NotImplementedError