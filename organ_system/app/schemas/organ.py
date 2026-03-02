import uuid
from datetime import datetime
from pydantic import BaseModel, Field
from app.models.organ import OrganStatus


class OrganCreate(BaseModel):
    donor_id: uuid.UUID
    organ_type: str = Field(..., min_length=1, max_length=100)
    blood_group: str = Field(..., pattern=r"^(A|B|AB|O)[+-]$")
    retrieval_timestamp: datetime
    max_viability_hours: float = Field(..., gt=0)


class OrganResponse(BaseModel):
    id: uuid.UUID
    donor_id: uuid.UUID
    organ_type: str
    blood_group: str
    retrieval_timestamp: datetime
    max_viability_hours: float
    status: OrganStatus

    model_config = {"from_attributes": True}
