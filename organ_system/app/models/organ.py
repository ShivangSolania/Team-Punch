import uuid
from datetime import datetime
from sqlalchemy import String, Float, DateTime, ForeignKey, Enum as SAEnum
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy.dialects.postgresql import UUID
from app.core.database import Base
import enum


class OrganStatus(str, enum.Enum):
    available = "available"
    allocated = "allocated"
    expired = "expired"


class Organ(Base):
    __tablename__ = "organs"

    id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    donor_id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), ForeignKey("donors.id"), nullable=False)
    organ_type: Mapped[str] = mapped_column(String(100), nullable=False)
    blood_group: Mapped[str] = mapped_column(String(10), nullable=False)
    retrieval_timestamp: Mapped[datetime] = mapped_column(DateTime, nullable=False)
    max_viability_hours: Mapped[float] = mapped_column(Float, nullable=False)
    status: Mapped[OrganStatus] = mapped_column(SAEnum(OrganStatus), default=OrganStatus.available, nullable=False)

    donor: Mapped["Donor"] = relationship("Donor", back_populates="organs")
    allocations: Mapped[list["Allocation"]] = relationship("Allocation", back_populates="organ")
    transport_events: Mapped[list["TransportEvent"]] = relationship("TransportEvent", back_populates="organ")
