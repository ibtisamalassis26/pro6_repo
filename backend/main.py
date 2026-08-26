from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from routes.detection import router as detection_router
from routes.threats import router as threats_router
from routes.websockets import router as websocket_router

app = FastAPI(title="Threat Intelligence Dashboard API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(detection_router)
app.include_router(threats_router)
app.include_router(websocket_router)


@app.get("/")
def root():
    return {"message": "Threat Intelligence Dashboard API is running."}
