from fastapi import APIRouter, HTTPException
from datetime import datetime, timedelta
import logging

from src.domain.entities import Session
from src.presentation.models.requests import SessionRequest
from src.presentation.models.responses import SessionResponse

logger = logging.getLogger(__name__)
router = APIRouter()

# Simple in-memory session storage for MVP
sessions = {}

@router.post("/sessions", response_model=SessionResponse)
async def create_session(request: SessionRequest = None):
    """Create anonymous user session"""
    
    try:
        expires_at = datetime.utcnow() + timedelta(hours=24)
        session = Session(
            expires_at=expires_at,
            preferences=request.user_preferences if request else {}
        )
        
        # Store in memory
        sessions[session.id] = session
        
        logger.info(f"Session created: {session.id}")
        return SessionResponse(
            session_id=session.id,
            expires_at=session.expires_at,
            created_at=session.created_at
        )
    except Exception as e:
        logger.error(f"Session creation failed: {e}")
        raise HTTPException(500, f"Session creation failed: {str(e)}")

@router.get("/sessions/{session_id}", response_model=SessionResponse)
async def get_session(session_id: str):
    """Get session by ID"""
    
    session = sessions.get(session_id)
    if not session:
        raise HTTPException(404, "Session not found")
    
    if session.is_expired:
        del sessions[session_id]
        raise HTTPException(410, "Session expired")
    
    return SessionResponse(
        session_id=session.id,
        expires_at=session.expires_at,
        created_at=session.created_at
    )

@router.put("/sessions/{session_id}")
async def update_session(session_id: str, request: SessionRequest):
    """Update session preferences"""
    
    session = sessions.get(session_id)
    if not session:
        raise HTTPException(404, "Session not found")
    
    if session.is_expired:
        del sessions[session_id]
        raise HTTPException(410, "Session expired")
    
    session.preferences.update(request.user_preferences or {})
    session.last_accessed = datetime.utcnow()
    
    return {"message": "Session updated successfully"}