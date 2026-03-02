import uuid
from datetime import datetime
from pydantic import BaseModel


class TransportStart(BaseModel):
    organ_id: uuid.UUID
    start_time: datetime
    estimated_arrival: datetime


class TransportUpdate(BaseModel):
    transport_event_id: uuid.UUID
    actual_arrival: datetime
    delay_flag: bool = False


class TransportResponse(BaseModel):
    id: uuid.UUID
    organ_id: uuid.UUID
    start_time: datetime
    estimated_arrival: datetime
    actual_arrival: datetime | None
    delay_flag: bool

    model_config = {"from_attributes": True}
