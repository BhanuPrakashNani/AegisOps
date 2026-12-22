from app.models.incident import IncidentCategory, Severity
from app.models.triage import TriageResult
import pytest
from pydantic import ValidationError

def test_triage_result_confidence_limit():
    with pytest.raises(ValidationError) as exc_info:
        triage_result = TriageResult(
            reasoning="Halluciantion because the llm is deviating from the goal and its very clear as per the result so confidence is high as well",
            category="hallucination",
            suggested_severity="high",
            confidence=1.5
        )
    assert exc_info.value.errors()[0]["loc"] == ("confidence",)


def test_triage_result_valid():
    result = TriageResult(
        reasoning="...",
        category=IncidentCategory.HALLUCINATION,
        suggested_severity=Severity.HIGH,
        confidence=0.9,
    )
    assert result.category == IncidentCategory.HALLUCINATION
    assert result.suggested_severity == Severity.HIGH
    assert result.confidence == 0.9
    assert result.reasoning == "..."