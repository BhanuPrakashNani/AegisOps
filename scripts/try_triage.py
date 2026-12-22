import os
from datetime import datetime, timezone

from dotenv import load_dotenv

from app.llm.gemini_client import GeminiClient
from app.models.incident import Incident, Severity, Status
from app.services.triage_service import triage_incident

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")
model = os.getenv("GEMINI_MODEL")
if not api_key or not model:
    raise SystemExit("Set GEMINI_API_KEY and GEMINI_MODEL in .env")

incident = Incident(
    incident_id="demo-1",
    application="support-chatbot",
    model_name="gpt-5",
    severity=Severity.LOW,
    description="The bot is telling customers our refund window is 90 days. Our policy is 30 days.",
    status=Status.OPEN,
    timestamp=datetime.now(timezone.utc),
)

client = GeminiClient(api_key=api_key, model=model)
result = triage_incident(incident, client)

print(result.model_dump_json(indent=2))