import uuid
from datetime import datetime
from sqlalchemy import String, Float, DateTime, ForeignKey, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy.dialects.postgresql import UUID
from app.core.database import Base


class AuditLog(Base):
    __tablename__ = "audit_logs"

    id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    allocation_id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), ForeignKey("allocations.id"), nullable=False)
    event_type: Mapped[str] = mapped_column(String(100), nullable=False)
    deviation_score: Mapped[float] = mapped_column(Float, default=0.0, nullable=False)
    fraud_risk_score: Mapped[float] = mapped_column(Float, default=0.0, nullable=False)
    previous_hash: Mapped[str] = mapped_column(Text, nullable=True)
    current_hash: Mapped[str] = mapped_column(Text, nullable=False)
    timestamp: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow, nullable=False)

    allocation: Mapped["Allocation"] = relationship("Allocation", back_populates="audit_logs")
