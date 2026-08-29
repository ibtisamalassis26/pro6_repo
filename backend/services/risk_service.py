from typing import Any


def interpret_risk(anomaly_score: float, is_anomaly: bool) -> dict[str, Any]:
    """Maps decision function scores to risk categories clearly across positive and negative bounds."""
    # Positive scores represent clean, standard baseline traffic
    if anomaly_score > 0.0:
        return {"risk_level": "Low", "classification": "Normal Activity"}

    # Negative scores represent varying severity levels of anomaly
    if anomaly_score >= -0.05:
        return {"risk_level": "Medium", "classification": "Suspicious Activity"}
    elif anomaly_score >= -0.15:
        return {"risk_level": "High", "classification": "High Risk Anomaly"}
    else:
        return {"risk_level": "Critical", "classification": "Critical Security Threat"}
