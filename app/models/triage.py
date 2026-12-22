from app.models.incident import IncidentCategory, Severity
from pydantic import BaseModel, Field

class TriageResult(BaseModel):
    reasoning: str = Field(
        description="One or two sentences explaining which category and severity fit this incident and why."
    )
    category: IncidentCategory = Field(
        description="The single category that best fits the incident. Use 'other' if no category clearly fits."
    )
    suggested_severity: Severity = Field(
        description="Your own assessment of severity based on user and business impact, independent of the severity the reporter assigned."
    )
    confidence: float = Field(
        ge=0,
        le=1,
        description="How confident you are in the chosen category, from 0.0 (guessing) to 1.0 (certain)."
    )
