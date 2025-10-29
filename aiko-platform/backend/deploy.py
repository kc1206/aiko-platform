#!/usr/bin/env python3
"""
Deployment script for AIKO platform
"""

import os
import subprocess
import sys
from pathlib import Path

def check_requirements():
    """Check if all requirements are met"""
    
    print("📋 Checking deployment requirements...")
    
    # Check if requirements.txt exists
    if not Path("requirements.txt").exists():
        print("❌ requirements.txt not found")
        return False
    
    # Check if main.py exists
    if not Path("src/main.py").exists():
        print("❌ src/main.py not found")
        return False
    
    print("✅ All requirements met")
    return True

def create_railway_config():
    """Create Railway deployment configuration"""
    
    print("🚂 Creating Railway configuration...")
    
    # Create railway.json
    railway_config = {
        "build": {
            "builder": "NIXPACKS"
        },
        "deploy": {
            "startCommand": "uvicorn src.main:app --host 0.0.0.0 --port $PORT",
            "healthcheckPath": "/api/v1/health"
        }
    }
    
    import json
    with open("railway.json", "w") as f:
        json.dump(railway_config, f, indent=2)
    
    print("✅ Railway configuration created")

def create_dockerfile():
    """Create Dockerfile for deployment"""
    
    print("🐳 Creating Dockerfile...")
    
    dockerfile_content = """FROM python:3.11-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

EXPOSE 8000

CMD ["uvicorn", "src.main:app", "--host", "0.0.0.0", "--port", "8000"]
"""
    
    with open("Dockerfile", "w") as f:
        f.write(dockerfile_content)
    
    print("✅ Dockerfile created")

def create_env_example():
    """Create .env.example file"""
    
    print("⚙️ Creating environment configuration...")
    
    env_content = """# AIKO Platform Configuration
DATABASE_URL=sqlite:///./aiko.db
HOST=0.0.0.0
PORT=8000
DEBUG=false
UPLOAD_DIR=storage
MAX_FILE_SIZE=1073741824
SESSION_TIMEOUT=86400
TRANSLATION_TIMEOUT=5
MAX_CONCURRENT_USERS=10
LOG_LEVEL=INFO
"""
    
    with open(".env.example", "w") as f:
        f.write(env_content)
    
    print("✅ Environment configuration created")

def main():
    """Main deployment preparation"""
    
    print("🚀 Preparing AIKO Platform for deployment...")
    
    if not check_requirements():
        sys.exit(1)
    
    create_railway_config()
    create_dockerfile()
    create_env_example()
    
    print("\n✅ Deployment preparation complete!")
    print("\n📝 Next steps:")
    print("1. Push code to GitHub repository")
    print("2. Connect repository to Railway")
    print("3. Deploy with: railway up")
    print("4. Set environment variables in Railway dashboard")
    
    print("\n🌐 Your AIKO platform will be available at:")
    print("https://your-app-name.railway.app")

if __name__ == "__main__":
    main()