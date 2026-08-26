from datetime import datetime, timezone
from typing import Any


def parse_log_entry(raw_log: dict[str, Any]) -> dict[str, Any]:
    """Parses and sanitizes raw network log dictionary entries."""
    parsed_time = raw_log.get("timestamp")
    if isinstance(parsed_time, str):
        parsed_time = datetime.fromisoformat(parsed_time)
    elif not isinstance(parsed_time, datetime):
        parsed_time = datetime.now(timezone.utc)

    return {
        "timestamp": parsed_time,
        "source_ip": str(raw_log.get("source_ip", "0.0.0.0")),
        "destination_ip": str(raw_log.get("destination_ip", "0.0.0.0")),
        "event_type": str(raw_log.get("event_type", "unknown")),
        "action": str(raw_log.get("action", "deny")),
        "port": int(raw_log.get("port", 80)),
        "status": str(raw_log.get("status", "unknown")),
        "failed_login_count": int(raw_log.get("failed_login_count", 0)),
        "request_rate_per_min": float(raw_log.get("request_rate_per_min", 0.0)),
    }
