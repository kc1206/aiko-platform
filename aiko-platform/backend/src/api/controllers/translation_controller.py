from fastapi import APIRouter, HTTPException, Depends
from typing import List
import logging

from src.services.translation_service import TranslationService
from src.presentation.models.requests import TranslationRequest
from src.presentation.models.responses import TranslationResponse

logger = logging.getLogger(__name__)
router = APIRouter()

def get_translation_service() -> TranslationService:
    return TranslationService()

@router.post("/videos/{video_id}/translations", response_model=TranslationResponse)
async def create_translation(
    video_id: str,
    request: TranslationRequest,
    service: TranslationService = Depends(get_translation_service)
):
    """Create translation job for video"""
    
    try:
        # Create translation job
        translation = await service.create_translation_job(video_id, request.target_language)
        
        # Process translation asynchronously (in real app would use background task)
        translation = await service.process_translation(translation)
        
        return TranslationResponse(
            id=translation.id,
            video_id=translation.video_id,
            language=translation.language,
            status=translation.status.value,
            transcript=translation.transcript,
            translated_text=translation.translated_text,
            audio_path=translation.audio_path,
            created_at=translation.created_at
        )
    except Exception as e:
        logger.error(f"Translation creation failed: {e}")
        raise HTTPException(500, f"Translation failed: {str(e)}")

@router.get("/translations/{translation_id}", response_model=TranslationResponse)
async def get_translation(
    translation_id: str,
    service: TranslationService = Depends(get_translation_service)
):
    """Get translation by ID"""
    
    # Mock implementation
    return TranslationResponse(
        id=translation_id,
        video_id="mock-video-id",
        language="es",
        status="completed",
        transcript="Hello, welcome to our video.",
        translated_text="Hola, bienvenido a nuestro video.",
        audio_path=f"storage/audio/{translation_id}_es.mp3",
        created_at="2025-01-28T15:00:00Z"
    )

@router.get("/videos/{video_id}/translations", response_model=List[TranslationResponse])
async def get_video_translations(
    video_id: str,
    service: TranslationService = Depends(get_translation_service)
):
    """Get all translations for a video"""
    
    try:
        translations = await service.get_translations_by_video(video_id)
        return [
            TranslationResponse(
                id=translation.id,
                video_id=translation.video_id,
                language=translation.language,
                status=translation.status.value,
                transcript=translation.transcript,
                translated_text=translation.translated_text,
                audio_path=translation.audio_path,
                created_at=translation.created_at
            )
            for translation in translations
        ]
    except Exception as e:
        logger.error(f"Translation listing failed: {e}")
        raise HTTPException(500, f"Listing failed: {str(e)}")