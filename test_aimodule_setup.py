#!/usr/bin/env python
"""
Aimodule Test & Setup Helper
Use this script to test detection functions with proper Django setup
"""

import os
import sys
import django

# ============================
# Setup Python Path
# ============================
PROJECT_DIR = r"D:\wildanimal"
if PROJECT_DIR not in sys.path:
    sys.path.insert(0, PROJECT_DIR)

# ============================
# Configure Django
# ============================
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'wildanimaldetection.settings')

try:
    django.setup()
    print("✅ Django configured successfully")
except Exception as e:
    print(f"⚠️ Django setup failed: {e}")
    sys.exit(1)

# ============================
# Now import Aimodule
# ============================
from myapp.Aimodule import (
    log_detection_to_database,
    detect_animals,
    detect_fire,
    ensure_django_configured
)

def test_database_logging():
    """Test database logging functionality"""
    print("\n" + "="*60)
    print("TEST: Database Logging")
    print("="*60)
    
    # Test animal detection logging
    result = log_detection_to_database(
        detection_type='animal',
        animal_class='lion',
        confidence=0.95,
        photo_path='/test/path/image.jpg'
    )
    
    if result:
        print(f"✅ Successfully logged detection: {result.id}")
        print(f"   Type: {result.detection_type}")
        print(f"   Animal: {result.animal_class}")
        print(f"   Confidence: {result.confidence}")
    else:
        print("⚠️ Failed to log detection")
    
    # Test fire detection logging
    result = log_detection_to_database(
        detection_type='fire',
        animal_class='wildfire',
        confidence=0.87,
        photo_path='/test/path/fire.jpg'
    )
    
    if result:
        print(f"\n✅ Successfully logged fire detection: {result.id}")
        print(f"   Type: {result.detection_type}")
        print(f"   Confidence: {result.confidence}")
    else:
        print("\n⚠️ Failed to log fire detection")


def test_django_configuration():
    """Test Django configuration"""
    print("\n" + "="*60)
    print("TEST: Django Configuration")
    print("="*60)
    
    is_configured = ensure_django_configured()
    
    if is_configured:
        print("✅ Django is properly configured")
        
        # Test importing models
        try:
            from myapp.models import detection
            print("✅ Can import Django models")
            
            # Count existing detections
            count = detection.objects.count()
            print(f"✅ Total detections in database: {count}")
        except Exception as e:
            print(f"⚠️ Error importing models: {e}")
    else:
        print("⚠️ Django configuration failed")


def main():
    """Run all tests"""
    print("\n")
    print("╔" + "="*58 + "╗")
    print("║" + " AIMODULE TEST & SETUP HELPER ".center(58) + "║")
    print("╚" + "="*58 + "╝")
    
    # Test configuration
    test_django_configuration()
    
    # Test database logging
    test_database_logging()
    
    print("\n" + "="*60)
    print("ALL TESTS COMPLETED")
    print("="*60 + "\n")


if __name__ == '__main__':
    main()
