"""
AIKO Multilingual Video Streaming Platform
Main FastAPI application entry point
"""

from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
import uvicorn
import logging

# Import controllers
from src.api.controllers.video_controller import router as video_router
from src.api.controllers.translation_controller import router as translation_router
from src.api.controllers.streaming_controller import router as streaming_router
from src.api.controllers.session_controller import router as session_router
from src.api.controllers.system_controller import router as system_router

# Import middleware and database
from src.api.middleware import error_handling_middleware, logging_middleware, setup_cors
from src.database import init_database
from src.core.config import settings
from src.core.logging_config import setup_logging

# Initialize logging
setup_logging()
logger = logging.getLogger(__name__)

# Create FastAPI application
app = FastAPI(
    title="AIKO Multilingual Video Streaming Platform",
    description="AI-powered video streaming with real-time multilingual translation",
    version="1.0.0"
)

# Setup middleware
setup_cors(app)
app.middleware("http")(error_handling_middleware)
app.middleware("http")(logging_middleware)

# Mount static files
app.mount("/storage", StaticFiles(directory="../../storage"), name="storage")

# Include API routes
app.include_router(system_router, prefix="/api/v1", tags=["system"])
app.include_router(video_router, prefix="/api/v1", tags=["videos"])
app.include_router(translation_router, prefix="/api/v1", tags=["translations"])
app.include_router(streaming_router, prefix="/api/v1", tags=["streaming"])
app.include_router(session_router, prefix="/api/v1", tags=["sessions"])

@app.on_event("startup")
async def startup_event():
    """Initialize application on startup"""
    logger.info("Starting AIKO Multilingual Video Streaming Platform")
    await init_database()
    logger.info("Application startup complete")

@app.get("/")
async def root():
    """Root endpoint"""
    return {
        "message": "AIKO Multilingual Video Streaming Platform",
        "version": "1.0.0",
        "status": "running"
    }

if __name__ == "__main__":
    uvicorn.run(app, host=settings.host, port=settings.port, debug=settings.debug)