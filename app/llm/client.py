from abc import ABC, abstractmethod
from pydantic import BaseModel


class LLMClient(ABC):

    @abstractmethod
    def generate_structured(self, prompt: str, schema: type[BaseModel]) -> BaseModel:
        ...