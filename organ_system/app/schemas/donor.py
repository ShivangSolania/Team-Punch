import uuid
from datetime import datetime
from pydantic import BaseModel, Field


class DonorCreate(BaseModel):
    name: str = Field(..., min_length=1, max_length=255)
    blood_group: str = Field(..., pattern=r"^(A|B|AB|O)[+-]$")
    age: int = Field(..., ge=0, le=120)


class DonorResponse(BaseModel):
    id: uuid.UUID
    name: str
    blood_group: str
    age: int
    created_at: datetime

    model_config = {"from_attributes": True}
