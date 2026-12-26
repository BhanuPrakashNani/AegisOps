from pydantic import BaseModel
from datetime import datetime
from enum import Enum

class Severity(str, Enum):
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"
    CRITICAL = "critical"

class Status(str, Enum):
    OPEN= "Open"
    INVESTIGATING = "Investigating"
    RESOLVED = "Resolved"
    CLOSED = "Closed"

class IncidentCategory(str, Enum):
    HALLUCINATION = "hallucination"
    QUALITY_DEGRADATION = "quality_degradation"
    SECURITY = "security"
    LATENCY = "latency"
    OUTAGE = "outage"
    COST_SPIKE = "cost_spike"
    OTHER = "other"
class Incident(BaseModel):
    incident_id: str
    application: str
    model_name: str
    severity: Severity
    description: str
    status: Status
    timestamp: datetime
    category: IncidentCategory | None = None

class IncidentCreate(BaseModel):
    application: str
    model_name: str
    severity: Severity
    description: str

class IncidentUpdate(BaseModel):
    application: str | None = None
    model_name: str | None = None
    severity: Severity | None = None
    description: str | None = None
    status: Status | None = None

