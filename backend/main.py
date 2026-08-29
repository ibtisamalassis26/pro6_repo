import logging

from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse

from routes.detection import router as detection_router
from routes.history import router as history_router

logger = logging.getLogger("uvicorn.error")

app = FastAPI(title="Threat Intelligence Dashboard API")

# Enable CORS for frontend dev server
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.exception_handler(Exception)
async def global_exception_handler(request: Request, exc: Exception):
    logger.error(f"Unhandled endpoint error: {exc}", exc_info=exc)
    return JSONResponse(
        status_code=500,
        content={
            "detail": "Internal Server Error",
            "error": str(exc),
        },
    )


app.include_router(detection_router)
app.include_router(history_router)


@app.get("/")
def root():
    return {"message": "Threat Intelligence Dashboard API is running."}
