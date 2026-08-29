import os
from datetime import datetime, timezone

import joblib
from sqlalchemy import desc, select

from db.connection import engine
from db.schema import create_tables, threat_logs
from services.feature_engineering import extract_features
from services.risk_service import interpret_risk

MODEL_PATH = os.path.join("models", "isolation_forest.joblib")

# Ensure table exists at startup
create_tables()


def process_event_detection(log_event: dict) -> dict:
    features = extract_features(log_event)

    if os.path.exists(MODEL_PATH):
        model = joblib.load(MODEL_PATH)
        pred = model.predict(features)[0]
        score = float(model.decision_function(features)[0])
        is_anomaly = bool(pred == -1)
    else:
        score = -0.02
        is_anomaly = True

    risk_data = interpret_risk(score, is_anomaly)

    result = {
        "source_ip": log_event.get("source_ip", "192.168.1.1"),
        "destination_ip": log_event.get("destination_ip", "10.0.0.1"),
        "timestamp": datetime.now(timezone.utc),
        "anomaly_score": round(score, 4),
        "rule_baseline_triggered": is_anomaly,
        "rule_reason": risk_data["classification"],
        "classification": risk_data["classification"],
        "risk_level": risk_data["risk_level"],
    }

    # Save record into PostgreSQL via SQLAlchemy Core
    with engine.begin() as conn:
        conn.execute(
            threat_logs.insert().values(
                source_ip=result["source_ip"],
                destination_ip=result["destination_ip"],
                anomaly_score=result["anomaly_score"],
                is_anomaly=result["rule_baseline_triggered"],
                classification=result["classification"],
                risk_level=result["risk_level"],
            )
        )

    return result


def fetch_recent_threats(limit: int = 50):
    query = select(threat_logs).order_by(desc(threat_logs.c.timestamp)).limit(limit)
    with engine.connect() as conn:
        result = conn.execute(query)
        return [dict(row._mapping) for row in result]
