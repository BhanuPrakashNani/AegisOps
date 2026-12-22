from google import genai
from google.genai import types
from pydantic import BaseModel

from app.llm.client import LLMClient


class GeminiClient(LLMClient):

    def __init__(self, api_key: str, model: str, timeout_ms: int = 30_000):
        self._client = genai.Client(
            api_key=api_key,
            http_options=types.HttpOptions(timeout=timeout_ms),
        )
        self._model = model

    def generate_structured(self, prompt: str, schema: type[BaseModel]) -> BaseModel:
        response = self._client.models.generate_content(
            model=self._model,
            contents=prompt,
            config=types.GenerateContentConfig(
                response_mime_type="application/json",
                response_schema=schema,
                max_output_tokens=2048,
                thinking_config=types.ThinkingConfig(thinking_level="low"),
            ),
        )
        return schema.model_validate_json(response.text)