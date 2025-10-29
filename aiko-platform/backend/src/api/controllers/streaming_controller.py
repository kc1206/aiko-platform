from fastapi import APIRouter, HTTPException, Depends
from typing import Optional, Dict, Any
import logging

from src.services.streaming_service import StreamingService
from src.services.translation_service import TranslationService

logger = logging.getLogger(__name__)
router = APIRouter()

def get_streaming_service() -> StreamingService:
    return StreamingService()

def get_translation_service() -> TranslationService:
    return TranslationService()

@router.get("/videos/{video_id}/stream")
async def get_stream_info(
    video_id: str,
    language: Optional[str] = None,
    streaming_service: StreamingService = Depends(get_streaming_service),
    translation_service: TranslationService = Depends(get_translation_service)
):
    """Get streaming information for video"""
    
    try:
        # Mock video object
        from src.domain.entities import Video, VideoStatus
        video = Video(
            id=video_id,
            title="Sample Video",
            status=VideoStatus.READY,
            duration=180.0
        )
        
        # Get translations
        translations = await translation_service.get_translations_by_video(video_id)
        
        # Get playback info
        playback_info = streaming_service.get_playback_info(video, translations)
        
        return playback_info
        
    except Exception as e:
        logger.error(f"Stream info failed: {e}")
        raise HTTPException(500, f"Stream info failed: {str(e)}")

@router.post("/videos/{video_id}/switch-language")
async def switch_language(
    video_id: str,
    language: str,
    position: float = 0.0,
    service: StreamingService = Depends(get_streaming_service)
):
    """Switch language during playback"""
    
    try:
        result = await service.switch_language(video_id, language, position)
        return result
        
    except Exception as e:
        logger.error(f"Language switch failed: {e}")
        raise HTTPException(500, f"Language switch failed: {str(e)}")

@router.get("/videos/{video_id}/video.mp4")
async def stream_video(video_id: str):
    """Stream video file"""
    
    # In real implementation, would stream file content
    return {"message": f"Streaming video {video_id}", "url": f"/storage/videos/{video_id}.mp4"}

@router.get("/videos/{video_id}/audio_{language}.mp3")
async def stream_audio(video_id: str, language: str):
    """Stream translated audio file"""
    
    # In real implementation, would stream audio content
    return {"message": f"Streaming {language} audio for video {video_id}", "url": f"/storage/audio/{video_id}_{language}.mp3"}