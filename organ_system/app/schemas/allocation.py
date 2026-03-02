import uuid
from datetime import datetime
from pydantic import BaseModel


class AllocationResponse(BaseModel):
    id: uuid.UUID
    organ_id: uuid.UUID
    recipient_id: uuid.UUID
    survival_probability: float
    risk_score: float
    override_flag: bool
    created_at: datetime

    model_config = {"from_attributes": True}


class AuditLogResponse(BaseModel):
    id: uuid.UUID
    allocation_id: uuid.UUID
    event_type: str
    deviation_score: float
    fraud_risk_score: float
    previous_hash: str | None
    current_hash: str
    timestamp: datetime

    model_config = {"from_attributes": True}
