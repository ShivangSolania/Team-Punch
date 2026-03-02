from app.models.recipient import Recipient
from app.models.organ import Organ
from app.core.logger import get_logger

logger = get_logger(__name__)

COMPATIBLE_BLOOD_GROUPS: dict[str, list[str]] = {
    "O-": ["O-"],
    "O+": ["O-", "O+"],
    "A-": ["O-", "A-"],
    "A+": ["O-", "O+", "A-", "A+"],
    "B-": ["O-", "B-"],
    "B+": ["O-", "O+", "B-", "B+"],
    "AB-": ["O-", "A-", "B-", "AB-"],
    "AB+": ["O-", "O+", "A-", "A+", "B-", "B+", "AB-", "AB+"],
}


def is_blood_group_compatible(donor_bg: str, recipient_bg: str) -> bool:
    return donor_bg in COMPATIBLE_BLOOD_GROUPS.get(recipient_bg, [])


def compute_match_score(recipient: Recipient) -> float:
    score = (
        recipient.urgency_level * 3
        + recipient.waiting_time_days * 0.5
        - recipient.distance_km * 0.2
    )
    return round(score, 4)


def rank_recipients(organ: Organ, recipients: list[Recipient]) -> list[tuple[Recipient, float]]:
    compatible = [
        r for r in recipients if is_blood_group_compatible(organ.blood_group, r.blood_group)
    ]
    if not compatible:
        logger.warning(f"No compatible recipients found for organ {organ.id}")
        return []

    ranked = [(r, compute_match_score(r)) for r in compatible]
    ranked.sort(key=lambda x: x[1], reverse=True)
    logger.info(f"Ranked {len(ranked)} recipients for organ {organ.id}")
    return ranked
