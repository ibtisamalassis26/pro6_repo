from typing import Any


def interpret_risk(anomaly_score: float, is_anomaly: bool) -> dict[str, Any]:
    """
    Maps raw Isolation Forest output to application risk levels.
    In scikit-learn, lower/more negative anomaly scores indicate higher degree of anomaly.
    """
    if not is_anomaly and anomaly_score >= -0.10:
        return {"risk_level": "Low", "classification": "Normal Activity"}
    elif anomaly_score >= -0.25:
        return {"risk_level": "Medium", "classification": "Suspicious Activity"}
    elif anomaly_score >= -0.40:
        return {"risk_level": "High", "classification": "High Risk Anomaly"}
    else:
        return {"risk_level": "Critical", "classification": "Critical Security Threat"}
