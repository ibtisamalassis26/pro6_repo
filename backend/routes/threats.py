from fastapi import APIRouter

from schemas.threat import ThreatDetectionResponse, ThreatStatsResponse
from services.detection_service import THREAT_HISTORY

router = APIRouter(prefix="/api", tags=["Threats"])


@router.get("/threats", response_model=list[ThreatDetectionResponse])
def get_threats():
    return THREAT_HISTORY[::-1]  # Return newest first


@router.get("/threats/stats", response_model=ThreatStatsResponse)
def get_threat_stats():
    total = len(THREAT_HISTORY)
    low = sum(1 for t in THREAT_HISTORY if t["risk_level"] == "Low")
    medium = sum(1 for t in THREAT_HISTORY if t["risk_level"] == "Medium")
    high = sum(1 for t in THREAT_HISTORY if t["risk_level"] == "High")
    critical = sum(1 for t in THREAT_HISTORY if t["risk_level"] == "Critical")

    return ThreatStatsResponse(
        total_threats=total,
        low_risk_count=low,
        medium_risk_count=medium,
        high_risk_count=high,
        critical_risk_count=critical,
    )
