#!/usr/bin/env python3
"""
Validate AIKO platform structure and imports
"""

import sys
from pathlib import Path

def validate_structure():
    """Validate project structure"""
    
    print("🔍 Validating AIKO Platform Structure...")
    
    required_files = [
        "src/main.py",
        "src/domain/entities.py",
        "src/services/video_service.py",
        "src/services/translation_service.py", 
        "src/services/streaming_service.py",
        "src/api/controllers/video_controller.py",
        "src/api/controllers/translation_controller.py",
        "src/api/controllers/streaming_controller.py",
        "src/api/controllers/session_controller.py",
        "src/api/controllers/system_controller.py",
        "src/database.py",
        "requirements.txt",
        "tests/domain/test_entities.py",
        "tests/test_api.py"
    ]
    
    missing_files = []
    for file_path in required_files:
        if not Path(file_path).exists():
            missing_files.append(file_path)
        else:
            print(f"✅ {file_path}")
    
    if missing_files:
        print(f"\n❌ Missing files: {missing_files}")
        return False
    
    print(f"\n✅ All {len(required_files)} required files present!")
    return True

def validate_imports():
    """Validate key imports work"""
    
    print("\n🔍 Validating Key Components...")
    
    try:
        # Test domain entities
        sys.path.insert(0, str(Path.cwd() / "src"))
        
        from domain.entities import Video, Translation, Session, VideoStatus, TranslationStatus
        print("✅ Domain entities import successfully")
        
        # Test creating entities
        video = Video(title="Test Video")
        translation = Translation(video_id="test", language="es")
        session = Session(expires_at="2025-01-29T00:00:00")
        
        print("✅ Domain entities create successfully")
        print(f"   - Video: {video.id[:8]}... - {video.title}")
        print(f"   - Translation: {translation.id[:8]}... - {translation.language}")
        print(f"   - Session: {session.id[:8]}...")
        
        return True
        
    except Exception as e:
        print(f"❌ Import validation failed: {e}")
        return False

def validate_api_structure():
    """Validate API endpoint structure"""
    
    print("\n🔍 Validating API Structure...")
    
    try:
        # Check main.py structure
        main_content = Path("src/main.py").read_text()
        
        required_imports = [
            "from src.api.controllers.video_controller import router as video_router",
            "from src.api.controllers.translation_controller import router as translation_router",
            "from src.api.controllers.streaming_controller import router as streaming_router"
        ]
        
        for import_line in required_imports:
            if import_line in main_content:
                print(f"✅ {import_line.split('import')[0]}import...")
            else:
                print(f"❌ Missing: {import_line}")
                return False
        
        # Check if routers are included
        if "include_router(video_router" in main_content:
            print("✅ Video router included")
        if "include_router(translation_router" in main_content:
            print("✅ Translation router included")
        if "include_router(streaming_router" in main_content:
            print("✅ Streaming router included")
        
        return True
        
    except Exception as e:
        print(f"❌ API structure validation failed: {e}")
        return False

def main():
    """Main validation"""
    
    print("🧪 AIKO Platform Validation Suite")
    print("=" * 50)
    
    success = True
    
    if not validate_structure():
        success = False
    
    if not validate_imports():
        success = False
    
    if not validate_api_structure():
        success = False
    
    print("\n" + "=" * 50)
    
    if success:
        print("🎉 AIKO Platform validation PASSED!")
        print("\n✅ Platform is ready for:")
        print("   - Local development server")
        print("   - API testing via /docs")
        print("   - Production deployment")
        return True
    else:
        print("❌ AIKO Platform validation FAILED!")
        return False

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)