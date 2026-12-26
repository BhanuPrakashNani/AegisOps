from functools import lru_cache
import os

from dotenv import load_dotenv

from app.db.incident_repository import IncidentRepository
from app.llm.client import LLMClient
from app.llm.gemini_client import GeminiClient


repository = IncidentRepository()

def get_repository():
    return repository

@lru_cache
def get_llm_client() -> LLMClient:
    load_dotenv()
    api_key = os.getenv("GEMINI_API_KEY")
    model = os.getenv("GEMINI_MODEL")
    if not api_key or not model:
        raise RuntimeError("GEMINI_API_KEY and GEMINI_MODEL must be set")
    return GeminiClient(api_key=api_key, model=model)
