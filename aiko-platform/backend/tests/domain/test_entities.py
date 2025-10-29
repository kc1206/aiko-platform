import pytest
from datetime import datetime, timedelta
from src.domain.entities import Video, Translation, Session, VideoStatus, TranslationStatus

def test_video_creation():
    video = Video(title="Test Video", description="Test Description")
    
    assert video.id is not None
    assert video.title == "Test Video"
    assert video.description == "Test Description"
    assert video.status == VideoStatus.UPLOADING
    assert isinstance(video.created_at, datetime)

def test_video_with_external_url():
    video = Video(
        title="YouTube Video",
        external_url="https://youtube.com/watch?v=test"
    )
    
    assert video.external_url == "https://youtube.com/watch?v=test"
    assert video.file_path is None

def test_translation_creation():
    translation = Translation(
        video_id="test-video-id",
        language="es"
    )
    
    assert translation.id is not None
    assert translation.video_id == "test-video-id"
    assert translation.language == "es"
    assert translation.status == TranslationStatus.PENDING

def test_session_creation():
    expires_at = datetime.utcnow() + timedelta(hours=24)
    session = Session(
        expires_at=expires_at,
        preferences={"language": "en"}
    )
    
    assert session.id is not None
    assert session.preferences == {"language": "en"}
    assert not session.is_expired

def test_session_expiration():
    expires_at = datetime.utcnow() - timedelta(hours=1)
    session = Session(expires_at=expires_at)
    
    assert session.is_expired