from typing import Any


def evaluate_rule_baseline(parsed_log: dict[str, Any]) -> tuple[bool, str]:
    """Applies hardcoded rule baseline logic to identify clear threats."""
    if parsed_log["failed_login_count"] >= 5:
        return True, "Baseline Rule Triggered: Excessive failed login attempts"

    if parsed_log["request_rate_per_min"] > 100:
        return True, "Baseline Rule Triggered: High request rate volume spike"

    return False, "Baseline Rule: Normal behavior"
