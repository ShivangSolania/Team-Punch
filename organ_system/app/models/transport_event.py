import uuid
from datetime import datetime
from sqlalchemy import Boolean, DateTime, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy.dialects.postgresql import UUID
from app.core.database import Base


class TransportEvent(Base):
    __tablename__ = "transport_events"

    id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    organ_id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), ForeignKey("organs.id"), nullable=False)
    start_time: Mapped[datetime] = mapped_column(DateTime, nullable=False)
    estimated_arrival: Mapped[datetime] = mapped_column(DateTime, nullable=False)
    actual_arrival: Mapped[datetime] = mapped_column(DateTime, nullable=True)
    delay_flag: Mapped[bool] = mapped_column(Boolean, default=False, nullable=False)

    organ: Mapped["Organ"] = relationship("Organ", back_populates="transport_events")
