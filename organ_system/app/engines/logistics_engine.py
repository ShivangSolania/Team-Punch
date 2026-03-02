from datetime import datetime
from app.models.transport_event import TransportEvent
from app.models.hospital import Hospital
from app.core.logger import get_logger

logger = get_logger(__name__)

DELAY_PENALTY_HOURS = 1.0


def compute_transport_time(event: TransportEvent) -> float:
    delta = event.estimated_arrival - event.start_time
    transport_hours = delta.total_seconds() / 3600.0

    if event.delay_flag:
        transport_hours += DELAY_PENALTY_HOURS
        logger.warning(f"Delay detected for transport event {event.id}. Added {DELAY_PENALTY_HOURS}h penalty.")

    return round(transport_hours, 4)


def assess_hospital_readiness(hospital: Hospital) -> dict:
    bed_factor = min(hospital.icu_beds_available / 10.0, 1.0)
    readiness_factor = hospital.readiness_score / 100.0
    composite_score = (readiness_factor * 0.7 + bed_factor * 0.3) * 100

    logger.info(f"Hospital {hospital.id} composite readiness: {composite_score:.2f}")
    return {
        "readiness_score": hospital.readiness_score,
        "icu_beds_available": hospital.icu_beds_available,
        "composite_score": round(composite_score, 2),
    }
