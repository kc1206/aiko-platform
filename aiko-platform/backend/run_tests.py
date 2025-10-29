#!/usr/bin/env python3
"""
Run all tests for AIKO platform
"""

import subprocess
import sys
from pathlib import Path

def run_tests():
    """Run pytest with coverage"""
    
    print("🧪 Running AIKO Platform Tests...")
    
    # Run pytest
    result = subprocess.run([
        sys.executable, "-m", "pytest", 
        "tests/", 
        "-v", 
        "--tb=short"
    ], cwd=Path(__file__).parent)
    
    if result.returncode == 0:
        print("\n✅ All tests passed!")
        return True
    else:
        print("\n❌ Some tests failed!")
        return False

def run_service_test():
    """Run the service test"""
    
    print("\n🔧 Running Service Tests...")
    
    result = subprocess.run([
        sys.executable, "test_app.py"
    ], cwd=Path(__file__).parent)
    
    return result.returncode == 0

if __name__ == "__main__":
    success = True
    
    # Run unit tests
    if not run_tests():
        success = False
    
    # Run service tests
    if not run_service_test():
        success = False
    
    if success:
        print("\n🎉 All tests passed! AIKO Platform is ready!")
        sys.exit(0)
    else:
        print("\n💥 Tests failed!")
        sys.exit(1)