from typing import Any

import pandas as pd

FEATURE_COLUMNS = [
    "failed_login_count",
    "request_rate_per_min",
    "port",
    "is_failed_status",
    "is_denied_action",
    "hour_of_day",
]


def extract_features(parsed_log: dict[str, Any]) -> list[float]:
    """Extracts numerical vector for a single log instance."""
    is_failed_status = 1.0 if parsed_log["status"] == "failed" else 0.0
    is_denied_action = 1.0 if parsed_log["action"] == "deny" else 0.0
    hour_of_day = float(parsed_log["timestamp"].hour)

    return [
        float(parsed_log["failed_login_count"]),
        float(parsed_log["request_rate_per_min"]),
        float(parsed_log["port"]),
        is_failed_status,
        is_denied_action,
        hour_of_day,
    ]


def extract_features_df(parsed_logs: list[dict[str, Any]]) -> pd.DataFrame:
    """Transforms a list of parsed logs into a DataFrame for ML training."""
    rows = [extract_features(log) for log in parsed_logs]
    return pd.DataFrame(rows, columns=FEATURE_COLUMNS)
