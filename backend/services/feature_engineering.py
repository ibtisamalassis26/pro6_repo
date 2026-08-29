import numpy as np


def extract_features(parsed_log: dict) -> np.ndarray:
    failed_logins = float(parsed_log.get("failed_login_count", 0))
    request_rate = float(parsed_log.get("request_rate_per_min", 0))

    # Features: [failed_login_count, request_rate_per_min]
    return np.array([[failed_logins, request_rate]])
