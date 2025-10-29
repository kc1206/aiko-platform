from typing import Optional, Dict, Any
import logging

from src.domain.entities import Video, Translation

logger = logging.getLogger(__name__)

class StreamingService:
    def __init__(self, base_url: str = "http://localhost:8000"):
        self.base_url = base_url
    
    def get_video_stream_url(self, video: Video, language: Optional[str] = None) -> Dict[str, str]:
        """Generate streaming URLs for video and audio"""
        
        video_url = f"{self.base_url}/storage/videos/{video.id}.mp4"
        
        urls = {
            "video": video_url,
            "original_audio": video_url  # Same file for original audio
        }
        
        if language:
            urls["translated_audio"] = f"{self.base_url}/storage/audio/{video.id}_{language}.mp3"
        
        logger.info(f"Generated stream URLs for video {video.id}, language: {language}")
        return urls
    
    async def switch_language(self, video_id: str, language: str, position: float = 0.0) -> Dict[str, Any]:
        """Handle language switching during playback"""
        
        try:
            # Generate new audio URL for the language
            audio_url = f"{self.base_url}/storage/audio/{video_id}_{language}.mp3"
            
            response = {
                "success": True,
                "audio_url": audio_url,
                "position": position,
                "language": language,
                "message": f"Switched to {language} at {position}s"
            }
            
            logger.info(f"Language switched for video {video_id} to {language}")
            return response
            
        except Exception as e:
            logger.error(f"Language switch failed: {e}")
            return {
                "success": False,
                "error": str(e),
                "message": "Failed to switch language"
            }
    
    def get_playback_info(self, video: Video, translations: list) -> Dict[str, Any]:
        """Get complete playback information"""
        
        available_languages = ["original"] + [t.language for t in translations if t.status.value == "completed"]
        
        return {
            "video_id": video.id,
            "title": video.title,
            "duration": video.duration,
            "video_url": f"{self.base_url}/storage/videos/{video.id}.mp4",
            "available_languages": available_languages,
            "translations": [
                {
                    "language": t.language,
                    "audio_url": f"{self.base_url}/storage/audio/{t.id}_{t.language}.mp3",
                    "status": t.status.value
                }
                for t in translations
            ]
        }