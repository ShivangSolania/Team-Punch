import math
from app.core.config import settings
from app.core.logger import get_logger

logger = get_logger(__name__)


def compute_survival_probability(base_score: float, transport_time_hours: float) -> float:
    k = settings.VIABILITY_K_CONSTANT
    probability = base_score * math.exp(-k * transport_time_hours)
    probability = max(0.0, min(1.0, probability))
    logger.debug(f"Survival probability: {probability:.4f} (base={base_score}, transport={transport_time_hours}h, k={k})")
    return round(probability, 4)
