import uuid
from datetime import datetime
from sqlalchemy import Float, Boolean, DateTime, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy.dialects.postgresql import UUID
from app.core.database import Base


class Allocation(Base):
    __tablename__ = "allocations"

    id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    organ_id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), ForeignKey("organs.id"), nullable=False)
    recipient_id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), ForeignKey("recipients.id"), nullable=False)
    survival_probability: Mapped[float] = mapped_column(Float, nullable=False)
    risk_score: Mapped[float] = mapped_column(Float, nullable=False)
    override_flag: Mapped[bool] = mapped_column(Boolean, default=False, nullable=False)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow, nullable=False)

    organ: Mapped["Organ"] = relationship("Organ", back_populates="allocations")
    recipient: Mapped["Recipient"] = relationship("Recipient", back_populates="allocations")
    audit_logs: Mapped[list["AuditLog"]] = relationship("AuditLog", back_populates="allocation")
