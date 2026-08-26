from fastapi import APIRouter

from schemas.threat import LogEventRequest, ThreatDetectionResponse
from services.agents.workflow import run_threat_analysis_crew
from services.detection_service import process_event_detection
from services.websocket_manager import manager

router = APIRouter(prefix="/api", tags=["Detection"])


@router.post("/detect", response_model=ThreatDetectionResponse)
async def detect_threat(log_event: LogEventRequest):
    result = process_event_detection(log_event.model_dump())

    # Trigger CrewAI report explanation for anomalous/suspicious events
    if result["risk_level"] in ["Medium", "High", "Critical"]:
        try:
            explanation = run_threat_analysis_crew(result)
            result["agent_report"] = explanation
        except Exception as e:  # noqa: BLE001
            result["agent_report"] = f"Agent explanation unavailable: {e!s}"
    else:
        result["agent_report"] = "Normal activity. No investigation required."

    # Push live notification to connected React clients via WebSockets
    await manager.broadcast(result)

    return result