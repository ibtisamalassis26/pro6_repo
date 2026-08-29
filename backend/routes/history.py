from fastapi import APIRouter
from sqlalchemy import func, select

from db.connection import engine
from db.schema import threat_logs
from services.detection_service import fetch_recent_threats

router = APIRouter(prefix="/api", tags=["History"])


@router.get("/threats")
async def get_threat_history():
    return fetch_recent_threats()


@router.get("/threats/stats")
async def get_threat_stats():
    with engine.connect() as conn:
        total = (
            conn.execute(select(func.count()).select_from(threat_logs)).scalar() or 0
        )
        low = (
            conn.execute(
                select(func.count())
                .select_from(threat_logs)
                .where(threat_logs.c.risk_level == "Low")
            ).scalar()
            or 0
        )
        medium = (
            conn.execute(
                select(func.count())
                .select_from(threat_logs)
                .where(threat_logs.c.risk_level == "Medium")
            ).scalar()
            or 0
        )
        high = (
            conn.execute(
                select(func.count())
                .select_from(threat_logs)
                .where(threat_logs.c.risk_level == "High")
            ).scalar()
            or 0
        )
        critical = (
            conn.execute(
                select(func.count())
                .select_from(threat_logs)
                .where(threat_logs.c.risk_level == "Critical")
            ).scalar()
            or 0
        )

    return {
        "total_threats": total,
        "low_risk_count": low,
        "medium_risk_count": medium,
        "high_risk_count": high,
        "critical_risk_count": critical,
    }
