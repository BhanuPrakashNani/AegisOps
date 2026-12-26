from pydantic import BaseModel
from app.llm.client import LLMClient


class FakeLLMClient(LLMClient):

    def __init__(self, result: BaseModel | None = None, error: Exception | None = None):
        self.result = result
        self.error = error
        self.prompts = []

    def generate_structured(self, prompt: str, schema: type[BaseModel]) -> BaseModel:
        self.prompts.append(prompt)
        if self.error is not None:
            raise self.error
        return self.result