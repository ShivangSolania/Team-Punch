import uuid
from datetime import datetime
from pydantic import BaseModel, Field


class RecipientCreate(BaseModel):
    name: str = Field(..., min_length=1, max_length=255)
    blood_group: str = Field(..., pattern=r"^(A|B|AB|O)[+-]$")
    urgency_level: int = Field(..., ge=1, le=5)
    waiting_time_days: float = Field(..., ge=0)
    distance_km: float = Field(..., ge=0)


class RecipientResponse(BaseModel):
    id: uuid.UUID
    name: str
    blood_group: str
    urgency_level: int
    waiting_time_days: float
    distance_km: float
    created_at: datetime

    model_config = {"from_attributes": True}
