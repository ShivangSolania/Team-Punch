import hashlib
import json
import uuid
from datetime import datetime


def compute_hash(previous_hash: str | None, allocation_data: dict) -> str:
    def default_serializer(obj):
        if isinstance(obj, (uuid.UUID, datetime)):
            return str(obj)
        raise TypeError(f"Object of type {type(obj)} is not JSON serializable")

    raw = (previous_hash or "") + json.dumps(allocation_data, sort_keys=True, default=default_serializer)
    return hashlib.sha256(raw.encode()).hexdigest()
