from pydantic import BaseModel
from app.llm.client import LLMClient


class FakeLLMClient(LLMClient):

    def __init__(self, result: BaseModel):
        self.result = result
        self.prompts = []

    def generate_structured(self, prompt: str, schema: type[BaseModel]) -> BaseModel:
        self.prompts.append(prompt)
        return self.result