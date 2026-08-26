from datetime import datetime

from pydantic import BaseModel, Field


class LogEventRequest(BaseModel):
    timestamp: datetime | None = None
    source_ip: str = Field(..., example="192.168.1.50")
    destination_ip: str = Field(..., example="10.0.0.1")
    event_type: str = Field(..., example="login")
    action: str = Field(..., example="deny")
    port: int = Field(..., example=22)
    status: str = Field(..., example="failed")
    failed_login_count: int = Field(..., ge=0, example=5)
    request_rate_per_min: float = Field(..., ge=0.0, example=120.0)


class ThreatDetectionResponse(BaseModel):
    classification: str
    anomaly_score: float
    risk_level: str
    rule_baseline_triggered: bool
    rule_reason: str
    source_ip: str
    destination_ip: str
    timestamp: datetime


class ThreatStatsResponse(BaseModel):
    total_threats: int
    low_risk_count: int
    medium_risk_count: int
    high_risk_count: int
    critical_risk_count: int
