from app.llm.client import LLMClient
from app.models.incident import Incident
from app.models.triage import TriageResult

def build_triage_prompt(incident: Incident) -> str:
    return f"""You are an on-call engineer triaging an incident in an LLM-powered application.
Application: {incident.application}
Model: {incident.model_name}
Reported severity: {incident.severity.value}
Description: {incident.description}

Classify this incident."""

def triage_incident(incident: Incident, llm_client: LLMClient) -> TriageResult:
    prompt = build_triage_prompt(incident)
    return llm_client.generate_structured(prompt, TriageResult)