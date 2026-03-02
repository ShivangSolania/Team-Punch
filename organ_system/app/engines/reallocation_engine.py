from app.models.recipient import Recipient
from app.models.organ import Organ
from app.engines.matching_engine import rank_recipients
from app.core.config import settings
from app.core.logger import get_logger

logger = get_logger(__name__)


def should_reallocate(risk_score: float) -> bool:
    return risk_score > settings.RISK_SCORE_THRESHOLD


def select_next_candidate(
    organ: Organ,
    recipients: list[Recipient],
    excluded_recipient_id: str,
) -> tuple[Recipient, float] | None:
    ranked = rank_recipients(organ, recipients)
    for recipient, score in ranked:
        if str(recipient.id) != str(excluded_recipient_id):
            logger.info(f"Reallocation: selected recipient {recipient.id} with score {score}")
            return recipient, score
    logger.warning(f"Reallocation failed: no alternate candidates for organ {organ.id}")
    return None
