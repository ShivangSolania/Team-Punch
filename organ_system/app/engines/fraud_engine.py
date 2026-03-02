from app.utils.hashing import compute_hash
from app.core.logger import get_logger

logger = get_logger(__name__)


def compute_deviation_score(algo_score: float, override_score: float) -> float:
    deviation = abs(algo_score - override_score)
    return round(deviation, 4)


def compute_fraud_risk_score(deviation_score: float, override_flag: bool) -> float:
    fraud_risk = deviation_score * 2 + (5.0 if override_flag else 0.0)
    logger.info(f"Fraud risk score: {fraud_risk:.4f} (deviation={deviation_score}, override={override_flag})")
    return round(fraud_risk, 4)


def generate_audit_hash(previous_hash: str | None, allocation_data: dict) -> str:
    current_hash = compute_hash(previous_hash, allocation_data)
    logger.debug(f"Generated hash: {current_hash[:16]}... (previous: {str(previous_hash)[:16] if previous_hash else 'None'})")
    return current_hash
