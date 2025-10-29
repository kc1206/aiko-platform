from fastapi import APIRouter, UploadFile, File, Form, HTTPException, Depends
from typing import Optional, List
import logging

from src.services.video_service import VideoProcessingService
from src.presentation.models.requests import ExternalVideoRequest
from src.presentation.models.responses import VideoResponse, BaseResponse

logger = logging.getLogger(__name__)
router = APIRouter()

def get_video_service() -> VideoProcessingService:
    return VideoProcessingService()

@router.post("/videos/upload", response_model=VideoResponse)
async def upload_video(
    file: UploadFile = File(...),
    title: Optional[str] = Form(None),
    service: VideoProcessingService = Depends(get_video_service)
):
    """Upload and process video file"""
    
    if not file.content_type.startswith('video/'):
        raise HTTPException(400, "File must be a video")
    
    try:
        video = await service.upload_video(file, title)
        return VideoResponse(
            id=video.id,
            title=video.title,
            description=video.description,
            duration=video.duration,
            file_path=video.file_path,
            external_url=video.external_url,
            status=video.status.value,
            created_at=video.created_at
        )
    except Exception as e:
        logger.error(f"Video upload failed: {e}")
        raise HTTPException(500, f"Upload failed: {str(e)}")

@router.post("/videos/external", response_model=VideoResponse)
async def add_external_video(
    request: ExternalVideoRequest,
    service: VideoProcessingService = Depends(get_video_service)
):
    """Add external video URL"""
    
    try:
        video = await service.process_external_url(request.url, request.title)
        return VideoResponse(
            id=video.id,
            title=video.title,
            description=video.description,
            duration=video.duration,
            file_path=video.file_path,
            external_url=video.external_url,
            status=video.status.value,
            created_at=video.created_at
        )
    except Exception as e:
        logger.error(f"External video processing failed: {e}")
        raise HTTPException(500, f"Processing failed: {str(e)}")

@router.get("/videos", response_model=List[VideoResponse])
async def list_videos(
    limit: int = 10,
    offset: int = 0,
    service: VideoProcessingService = Depends(get_video_service)
):
    """List available videos"""
    
    try:
        videos = await service.list_videos(limit, offset)
        return [
            VideoResponse(
                id=video.id,
                title=video.title,
                description=video.description,
                duration=video.duration,
                file_path=video.file_path,
                external_url=video.external_url,
                status=video.status.value,
                created_at=video.created_at
            )
            for video in videos
        ]
    except Exception as e:
        logger.error(f"Video listing failed: {e}")
        raise HTTPException(500, f"Listing failed: {str(e)}")

@router.get("/videos/{video_id}", response_model=VideoResponse)
async def get_video(
    video_id: str,
    service: VideoProcessingService = Depends(get_video_service)
):
    """Get video by ID"""
    
    # Mock implementation - in real app would query database
    return VideoResponse(
        id=video_id,
        title="Sample Video",
        description="Sample Description",
        duration=180.0,
        status="ready",
        created_at="2025-01-28T15:00:00Z"
    )