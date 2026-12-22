from datetime import datetime, timezone

import pytest
from app.models.incident import Incident, Severity, Status
from app.models.triage import TriageResult
from app.services.triage_service import triage_incident
from tests.fakes import FakeLLMClient

@pytest.fixture
def incident():
    return Incident(
        incident_id="1",
        application="AegisOps",
        model_name="gpt-5",
        severity=Severity.HIGH,
        description="Latency increased",
        status=Status.OPEN,
        timestamp=datetime.now(timezone.utc),
    )



def test_triage_incident_returns_llm_result(incident):
    expected = TriageResult(
        reasoning="The latency has clearly increased hence the high confidence and the issue is related to latency so the category is also set the same.",
        category="latency",
        suggested_severity="high",
        confidence=0.9
    )
    fake = FakeLLMClient(expected)

    result = triage_incident(incident, fake)

    assert result == expected
    assert len(fake.prompts) == 1

def test_triage_prompt_includes_incident_details(incident):
    fake = FakeLLMClient(
        TriageResult(
            reasoning="The latency has clearly increased hence the high confidence and the issue is related to latency so the category is also set the same.",
            category="latency",
            suggested_severity="high",
            confidence=0.9
        )
    )

    triage_incident(incident, fake)

    prompt = fake.prompts[0]
    assert incident.description in prompt
    assert f"Reported severity: {incident.severity.value}" in prompt
    assert incident.application in prompt
    assert incident.model_name in prompt