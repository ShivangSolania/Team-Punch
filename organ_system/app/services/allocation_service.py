import uuid
from datetime import datetime
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from fastapi import HTTPException

from app.models.organ import Organ, OrganStatus
from app.models.recipient import Recipient
from app.models.allocation import Allocation
from app.models.audit_log import AuditLog
from app.models.transport_event import TransportEvent
from app.models.hospital import Hospital

from app.engines.matching_engine import rank_recipients
from app.engines.viability_engine import compute_survival_probability
from app.engines.logistics_engine import compute_transport_time, assess_hospital_readiness
from app.engines.risk_engine import compute_risk_score
from app.engines.fraud_engine import compute_deviation_score, compute_fraud_risk_score, generate_audit_hash
from app.engines.reallocation_engine import should_reallocate, select_next_candidate

from app.core.logger import get_logger

logger = get_logger(__name__)


async def run_allocation(organ_id: uuid.UUID, db: AsyncSession) -> Allocation:
    # Fetch organ
    organ = await db.get(Organ, organ_id)
    if not organ:
        raise HTTPException(status_code=404, detail="Organ not found")
    if organ.status != OrganStatus.available:
        raise HTTPException(status_code=400, detail=f"Organ is not available (status={organ.status})")

    # Fetch all recipients
    result = await db.execute(select(Recipient))
    recipients = result.scalars().all()
    if not recipients:
        raise HTTPException(status_code=404, detail="No recipients found")

    # Rank recipients
    ranked = rank_recipients(organ, list(recipients))
    if not ranked:
        raise HTTPException(status_code=400, detail="No compatible recipients found")

    best_recipient, best_score = ranked[0]

    # Fetch latest transport event for logistics
    transport_result = await db.execute(
        select(TransportEvent).where(TransportEvent.organ_id == organ_id).order_by(TransportEvent.start_time.desc())
    )
    transport_event = transport_result.scalars().first()

    transport_time_hours = 2.0  # default estimate
    readiness_score = 80.0      # default

    if transport_event:
        transport_time_hours = compute_transport_time(transport_event)

    # Fetch best hospital for readiness
    hospital_result = await db.execute(
        select(Hospital).order_by(Hospital.readiness_score.desc())
    )
    hospital = hospital_result.scalars().first()
    if hospital:
        info = assess_hospital_readiness(hospital)
        readiness_score = info["composite_score"]

    # Viability and risk
    max_score = 1.0
    survival_prob = compute_survival_probability(max_score, transport_time_hours)
    risk_score = compute_risk_score(transport_time_hours, organ.max_viability_hours, readiness_score)

    override_flag = False
    final_recipient = best_recipient
    final_score = best_score

    # Reallocation check
    if should_reallocate(risk_score) and len(ranked) > 1:
        logger.warning(f"Risk score {risk_score} exceeds threshold. Triggering reallocation.")
        alt = select_next_candidate(organ, list(recipients), str(best_recipient.id))
        if alt:
            final_recipient, final_score = alt
            override_flag = True

    # Create allocation
    allocation = Allocation(
        id=uuid.uuid4(),
        organ_id=organ.id,
        recipient_id=final_recipient.id,
        survival_probability=survival_prob,
        risk_score=risk_score,
        override_flag=override_flag,
    )
    db.add(allocation)

    # Update organ status
    organ.status = OrganStatus.allocated

    await db.flush()

    # Fraud + Audit
    algo_score = best_score
    override_score = final_score
    deviation_score = compute_deviation_score(algo_score, override_score)
    fraud_risk_score = compute_fraud_risk_score(deviation_score, override_flag)

    # Fetch previous hash
    prev_log_result = await db.execute(
        select(AuditLog).order_by(AuditLog.timestamp.desc())
    )
    prev_log = prev_log_result.scalars().first()
    previous_hash = prev_log.current_hash if prev_log else None

    allocation_data = {
        "allocation_id": str(allocation.id),
        "organ_id": str(organ.id),
        "recipient_id": str(final_recipient.id),
        "survival_probability": survival_prob,
        "risk_score": risk_score,
        "override_flag": override_flag,
    }
    current_hash = generate_audit_hash(previous_hash, allocation_data)

    audit = AuditLog(
        id=uuid.uuid4(),
        allocation_id=allocation.id,
        event_type="REALLOCATION" if override_flag else "ALLOCATION",
        deviation_score=deviation_score,
        fraud_risk_score=fraud_risk_score,
        previous_hash=previous_hash,
        current_hash=current_hash,
        timestamp=datetime.utcnow(),
    )
    db.add(audit)
    await db.commit()
    await db.refresh(allocation)

    logger.info(f"Allocation complete: organ={organ_id}, recipient={final_recipient.id}, risk={risk_score}, override={override_flag}")
    return allocation
