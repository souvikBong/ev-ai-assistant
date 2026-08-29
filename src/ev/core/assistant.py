from ev.llm.client import LLMClient


class Assistant:
    """Core orchestration layer for E.V."""

    def __init__(self, llm_client: LLMClient):
        self.llm_client = llm_client

    def ask(self, user_input: str) -> str:
        return self.llm_client.generate_response(user_input)