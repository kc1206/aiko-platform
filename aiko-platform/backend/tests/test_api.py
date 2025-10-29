import pytest
from fastapi.testclient import TestClient
from src.main import app

client = TestClient(app)

def test_health_check():
    """Test health check endpoint"""
    response = client.get("/api/v1/health")
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "healthy"
    assert "service" in data

def test_get_languages():
    """Test supported languages endpoint"""
    response = client.get("/api/v1/languages")
    assert response.status_code == 200
    data = response.json()
    assert "languages" in data
    assert len(data["languages"]) > 0

def test_list_videos():
    """Test video listing endpoint"""
    response = client.get("/api/v1/videos")
    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, list)

def test_create_session():
    """Test session creation"""
    response = client.post("/api/v1/sessions")
    assert response.status_code == 200
    data = response.json()
    assert "session_id" in data
    assert "expires_at" in data

def test_get_stream_info():
    """Test stream info endpoint"""
    response = client.get("/api/v1/videos/test-video/stream")
    assert response.status_code == 200
    data = response.json()
    assert "video_id" in data
    assert "available_languages" in data

def test_root_endpoint():
    """Test root endpoint"""
    response = client.get("/")
    assert response.status_code == 200
    data = response.json()
    assert data["message"] == "AIKO Multilingual Video Streaming Platform"
    assert data["status"] == "running"