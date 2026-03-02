from app.core.logger import get_logger

logger = get_logger(__name__)


def compute_risk_score(transport_time_hours: float, max_viability_hours: float, readiness_score: float) -> float:
    time_ratio = transport_time_hours / max_viability_hours if max_viability_hours > 0 else 1.0
    readiness_penalty = 1.0 - (readiness_score / 100.0)
    risk = time_ratio + readiness_penalty
    risk = max(0.0, min(2.0, risk))
    logger.debug(f"Risk score: {risk:.4f} (time_ratio={time_ratio:.4f}, readiness_penalty={readiness_penalty:.4f})")
    return round(risk, 4)
