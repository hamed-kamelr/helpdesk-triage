from datetime import datetime
from pydantic import BaseModel, EmailStr


class TicketCreate(BaseModel):
    title: str
    description: str
    submitter_name: str
    submitter_email: str


class StatusUpdate(BaseModel):
    status: str


class TicketOut(BaseModel):
    id: int
    title: str
    description: str
    submitter_name: str
    submitter_email: str
    status: str
    category: str
    urgency: str
    assigned_queue: str
    ai_reasoning: str
    suggested_response: str
    created_at: datetime
    updated_at: datetime

    model_config = {"from_attributes": True}


class StatsOut(BaseModel):
    total: int
    by_status: dict[str, int]
    by_urgency: dict[str, int]
    by_category: dict[str, int]
