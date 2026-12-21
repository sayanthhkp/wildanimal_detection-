# Aimodule Setup & Usage Guide

## Issue: Django Settings Not Configured

If you see this error:
```
⚠️ Could not log to database: Requested setting INSTALLED_APPS, but settings are not configured.
```

This means Django isn't properly initialized before using the Aimodule.

## Solution: Django Initialization

The Aimodule now automatically configures Django when imported. However, there are a few ways to ensure it works:

### 1. **Running from Django Views (Recommended)**
When using Aimodule from Django views, Django is already configured:

```python
# views.py
from myapp.Aimodule import detect_animals, log_detection_to_database

def my_detection_view(request):
    # Django is already set up, use functions directly
    result = detect_animals(frame)
    log_detection_to_database('animal', 'lion', 0.95)
```

### 2. **Running Standalone Scripts**
If running Aimodule from a standalone script, add this at the top:

```python
import os
import django
import sys

# Add project to path
sys.path.insert(0, r'D:\wildanimal')

# Configure Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'wildanimaldetection.settings')
django.setup()

# Now import from Aimodule
from myapp.Aimodule import detect_animals, log_detection_to_database
```

### 3. **Using manage.py shell**
Best way to test Django functions:

```bash
cd D:\wildanimal
python manage.py shell

>>> from myapp.Aimodule import detect_animals, log_detection_to_database
>>> # Functions work without issues
```

## Automated Django Setup

The Aimodule.py now includes automatic Django setup:

```python
# This is done automatically at the top of Aimodule.py
import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'wildanimaldetection.settings')
django.setup()
```

This means you can import from Aimodule in most contexts and Django will be configured.

## Troubleshooting

### Error: "already configured"
This occurs when Django.setup() is called multiple times. This is normal and the code handles it gracefully.

### Error: "No module named 'myapp'"
Make sure the project directory is in Python path:
```python
sys.path.insert(0, r'D:\wildanimal')
```

### Database operations still failing
Ensure:
1. Django is running on the same Python interpreter
2. Database (db.sqlite3) is in the correct location
3. Migrations have been run: `python manage.py migrate`

## Functions Reference

### log_detection_to_database()
```python
log_detection_to_database(
    detection_type='animal',  # 'animal', 'fire', 'human'
    animal_class='lion',      # Specific animal name
    confidence=0.95,          # Detection confidence 0-1
    photo_path='/path/to/image.jpg'  # Optional path to saved image
)
```

Returns: Detection model object or None if failed

## Testing

Run tests with proper Django setup:

```bash
cd D:\wildanimal
python manage.py shell < myapp/test_detection.py
```

Or use the included test runner which handles Django setup automatically.
