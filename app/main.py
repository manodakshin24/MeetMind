from fastapi import FastAPI
from app.api.health import router as health_router
from app.api.meetings import router as meetings_router
from app.utils.logger import get_logger
from app.utils.config import load_settings

# Initialize logger and config
logger = get_logger()
settings = load_settings()

def create_app() -> FastAPI:
    app = FastAPI(
        title="MeetMind Recording & Transcription Service",
        version="1.0.0",
        description="Handles meeting ingestion, recording, and transcription."
    )

    # Routers
    app.include_router(health_router, prefix="/health", tags=["Health"])
    app.include_router(meetings_router, prefix="/meetings", tags=["Meetings"])

    logger.info("FastAPI application initialized")
    return app

app = create_app()

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "app.main:app",
        host="0.0.0.0",
        port=8000,
        reload=True
    )
