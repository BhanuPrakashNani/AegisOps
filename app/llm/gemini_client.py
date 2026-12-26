from google import genai
from google.genai import types
from pydantic import BaseModel

from app.llm.client import LLMClient
from google.genai import errors as genai_errors
from pydantic import ValidationError
from app.llm.client import LLMClient
from app.llm.errors import (
    LLMInvalidResponseError,
    LLMTimeoutError,
    LLMUnavailableError,
)


class GeminiClient(LLMClient):

    def __init__(self, api_key: str, model: str, timeout_ms: int = 30_000):
        self._client = genai.Client(
            api_key=api_key,
            http_options=types.HttpOptions(timeout=timeout_ms),
        )
        self._model = model

    def generate_structured(self, prompt: str, schema: type[BaseModel]) -> BaseModel:
        try:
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

        except genai_errors.APIError as e:
            if e.code == 504:
                raise LLMTimeoutError("Gemini did not respond in time") from e
            if e.code in (429, 500, 503):
                raise LLMUnavailableError from e
            raise

        try:
            return schema.model_validate_json(response.text)
        except ValidationError as e:
            raise LLMInvalidResponseError from e