from fastapi import APIRouter, WebSocket, WebSocketDisconnect

from services.websocket_manager import manager

router = APIRouter(tags=["WebSockets"])


@router.websocket("/ws/threats")
async def websocket_threats_endpoint(websocket: WebSocket):
    await manager.connect(websocket)
    try:
        while True:
            # Keep connection open to listen or send periodic heartbeats
            await websocket.receive_text()
    except WebSocketDisconnect:
        manager.disconnect(websocket)
