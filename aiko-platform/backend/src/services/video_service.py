import asyncio
from pathlib import Path
from typing import Optional, List
from fastapi import UploadFile, HTTPException
import logging

from src.domain.entities import Video, VideoStatus
from src.data.adapters.video_services import MockVideoService

logger = logging.getLogger(__name__)

class VideoProcessingService:
    def __init__(self, upload_dir: str = "storage/videos"):
        self.upload_dir = Path(upload_dir)
        self.upload_dir.mkdir(parents=True, exist_ok=True)
        self.video_adapter = MockVideoService()
    
    async def upload_video(self, file: UploadFile, title: Optional[str] = None) -> Video:
        """Process uploaded video file"""
        
        # Create video entity
        video = Video(
            title=title or file.filename,
            status=VideoStatus.UPLOADING
        )
        
        try:
            # Save file
            file_path = self.upload_dir / f"{video.id}.mp4"
            content = await file.read()
            
            with open(file_path, "wb") as f:
                f.write(content)
            
            video.file_path = str(file_path)
            video.status = VideoStatus.PROCESSING
            
            # Mock processing
            await asyncio.sleep(1)
            video.status = VideoStatus.READY
            video.duration = 120.0  # Mock duration
            
            logger.info(f"Video uploaded successfully: {video.id}")
            return video
            
        except Exception as e:
            logger.error(f"Video upload failed: {e}")
            video.status = VideoStatus.FAILED
            raise HTTPException(500, f"Upload failed: {str(e)}")
    
    async def process_external_url(self, url: str, title: Optional[str] = None) -> Video:
        """Process external video URL"""
        
        video = Video(
            title=title,
            external_url=url,
            status=VideoStatus.PROCESSING
        )
        
        try:
            # Get video info from external service
            video_info = await self.video_adapter.get_video_info(url)
            
            video.title = video.title or video_info.get("title")
            video.duration = video_info.get("duration")
            video.status = VideoStatus.READY
            
            logger.info(f"External video processed: {video.id}")
            return video
            
        except Exception as e:
            logger.error(f"External video processing failed: {e}")
            video.status = VideoStatus.FAILED
            raise HTTPException(500, f"External video processing failed: {str(e)}")
    
    async def get_video_status(self, video_id: str) -> VideoStatus:
        """Get video processing status"""
        # Mock implementation - in real app would query database
        return VideoStatus.READY
    
    async def list_videos(self, limit: int = 10, offset: int = 0) -> List[Video]:
        """List available videos"""
        # Mock implementation
        return [
            Video(
                id="mock-1",
                title="Sample Video 1",
                status=VideoStatus.READY,
                duration=180.0
            ),
            Video(
                id="mock-2", 
                title="Sample Video 2",
                status=VideoStatus.READY,
                duration=240.0
            )
        ]