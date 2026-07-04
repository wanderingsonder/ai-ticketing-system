from datetime import datetime
from typing import Optional
from pydantic import BaseModel, Field


class TicketIn(BaseModel):
    subject: str = Field(..., min_length=1)
    description: str = Field(..., min_length=1)
    customer_name: Optional[str] = None
    customer_email: Optional[str] = None


class TicketOut(BaseModel):
    id: int
    subject: str
    description: str
    customer_name: Optional[str]
    customer_email: Optional[str]
    category: str
    confidence: float
    severity: str
    assigned_team: str
    sla_hours: int
    suggested_response: str
    diagnostic_questions: list[str]
    solutions: list[str]
    status: str
    created_at: datetime
    resolved_at: Optional[datetime] = None


class ResolveIn(BaseModel):
    resolution_note: Optional[str] = None


class MetricsOut(BaseModel):
    total_tickets: int
    open_tickets: int
    resolved_tickets: int
    avg_resolution_minutes: Optional[float]
    category_breakdown: dict[str, int]
    severity_breakdown: dict[str, int]
    team_breakdown: dict[str, int]
    avg_confidence: Optional[float]
