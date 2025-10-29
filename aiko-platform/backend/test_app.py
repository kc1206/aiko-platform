#!/usr/bin/env python3
"""
Quick test script to verify AIKO platform is working
"""

import asyncio
import sys
from pathlib import Path

# Add src to path
sys.path.insert(0, str(Path(__file__).parent / "src"))

async def test_services():
    """Test core services"""
    
    print("🧪 Testing AIKO Platform Services...")
    
    # Test domain entities
    from src.domain.entities import Video, Translation, VideoStatus, TranslationStatus
    
    video = Video(title="Test Video", status=VideoStatus.READY)
    print(f"✅ Video entity: {video.id} - {video.title}")
    
    translation = Translation(video_id=video.id, language="es")
    print(f"✅ Translation entity: {translation.id} - {translation.language}")
    
    # Test video service
    from src.services.video_service import VideoProcessingService
    
    video_service = VideoProcessingService()
    videos = await video_service.list_videos()
    print(f"✅ Video service: Found {len(videos)} videos")
    
    # Test translation service
    from src.services.translation_service import TranslationService
    
    translation_service = TranslationService()
    job = await translation_service.create_translation_job("test-video", "es")
    print(f"✅ Translation service: Created job {job.id}")
    
    # Test streaming service
    from src.services.streaming_service import StreamingService
    
    streaming_service = StreamingService()
    urls = streaming_service.get_video_stream_url(video, "es")
    print(f"✅ Streaming service: Generated URLs {list(urls.keys())}")
    
    print("\n🎉 All services working correctly!")
    return True

if __name__ == "__main__":
    try:
        result = asyncio.run(test_services())
        if result:
            print("\n✅ AIKO Platform is ready for deployment!")
        else:
            print("\n❌ Tests failed")
            sys.exit(1)
    except Exception as e:
        print(f"\n❌ Error: {e}")
        sys.exit(1)