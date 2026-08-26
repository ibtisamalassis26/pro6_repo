import os
from typing import Any

import joblib

from services.feature_engineering import extract_features
from services.log_parser import parse_log_entry
from services.risk_service import interpret_risk
from services.rule_detector import evaluate_rule_baseline

# Global in-memory log of detected events for demo dashboard retrieval
THREAT_HISTORY: list[dict[str, Any]] = []

MODEL_PATH = os.path.join("models", "isolation_forest.joblib")
model = None

if os.path.exists(MODEL_PATH):
    model = joblib.load(MODEL_PATH)


def process_event_detection(raw_log: dict[str, Any]) -> dict[str, Any]:
    global model
    if model is None and os.path.exists(MODEL_PATH):
        model = joblib.load(MODEL_PATH)

    parsed = parse_log_entry(raw_log)
    rule_triggered, rule_reason = evaluate_rule_baseline(parsed)

    features = extract_features(parsed)

    if model:
        prediction = model.predict([features])[0]  # -1 for anomaly, 1 for normal
        score = float(model.decision_function([features])[0])
        is_anomaly = prediction == -1
    else:
        # Fallback if model not trained yet
        is_anomaly = rule_triggered
        score = -0.30 if rule_triggered else 0.10

    risk_info = interpret_risk(score, is_anomaly)

    result = {
        "classification": risk_info["classification"],
        "anomaly_score": round(score, 4),
        "risk_level": risk_info["risk_level"],
        "rule_baseline_triggered": rule_triggered,
        "rule_reason": rule_reason,
        "source_ip": parsed["source_ip"],
        "destination_ip": parsed["destination_ip"],
        "timestamp": parsed["timestamp"],
    }

    THREAT_HISTORY.append(result)
    return result