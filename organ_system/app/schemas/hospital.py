import uuid
from pydantic import BaseModel, Field


class HospitalCreate(BaseModel):
    name: str = Field(..., min_length=1, max_length=255)
    location: str = Field(..., min_length=1, max_length=255)
    icu_beds_available: int = Field(..., ge=0)
    readiness_score: float = Field(..., ge=0, le=100)


class HospitalResponse(BaseModel):
    id: uuid.UUID
    name: str
    location: str
    icu_beds_available: int
    readiness_score: float

    model_config = {"from_attributes": True}
