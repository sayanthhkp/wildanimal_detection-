# Django Settings Configuration Error - Troubleshooting Guide

## Error Message
```
⚠️ Could not log to database: Requested setting INSTALLED_APPS, but settings are not configured. 
You must either define the environment variable DJANGO_SETTINGS_MODULE or call settings.configure() 
before accessing settings.
```

## What This Means

Django needs to be initialized before you can use any database models. This error occurs when:
- Django models are accessed outside of Django context
- Django hasn't been properly set up
- Settings are not configured

## Solutions

### Solution 1: Use Django Shell (Easiest)
If you just want to test detection functions in Django shell:

```bash
cd D:\wildanimal
python manage.py shell
```

Then in the shell:
```python
from myapp.Aimodule import log_detection_to_database
result = log_detection_to_database('animal', 'lion', 0.95)
```

Django is automatically configured in manage.py shell.

---

### Solution 2: Use Django Management Command
Create a management command in `myapp/management/commands/test_detection.py`:

```python
from django.core.management.base import BaseCommand
from myapp.Aimodule import log_detection_to_database

class Command(BaseCommand):
    help = 'Test detection logging'
    
    def handle(self, *args, **options):
        result = log_detection_to_database('animal', 'lion', 0.95)
        if result:
            self.stdout.write(self.style.SUCCESS(f'Logged: {result.id}'))
```

Then run:
```bash
python manage.py test_detection
```

---

### Solution 3: Manual Django Setup in Script
Add this to the top of your script:

```python
import os
import django
import sys

# Add project to path
sys.path.insert(0, r'D:\wildanimal')

# Configure Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'wildanimaldetection.settings')
django.setup()

# Now import and use Aimodule
from myapp.Aimodule import log_detection_to_database
result = log_detection_to_database('animal', 'lion', 0.95)
```

**This is what Aimodule.py now does automatically!**

---

### Solution 4: Use the Provided Helper Script
We've created a helper script with Django setup already done:

```bash
cd D:\wildanimal
python test_aimodule_setup.py
```

This script:
- ✅ Properly configures Django
- ✅ Tests database logging
- ✅ Provides detailed output
- ✅ Shows how to use Aimodule correctly

---

## Automatic Fix in Aimodule.py

**Aimodule.py now automatically configures Django** by including this at the top:

```python
import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'wildanimaldetection.settings')

try:
    django.setup()
except RuntimeError:
    pass  # Already configured
```

This means in most cases, you can just import and use functions without issues.

---

## Checking if Django is Configured

Use the helper function:

```python
from myapp.Aimodule import ensure_django_configured

# This will configure Django if needed
is_configured = ensure_django_configured()

if is_configured:
    # Safe to use database functions
    from myapp.Aimodule import log_detection_to_database
    log_detection_to_database('animal', 'lion', 0.95)
```

---

## Common Issues & Fixes

### Issue: "ModuleNotFoundError: No module named 'myapp'"
**Fix:** Add project to Python path:
```python
import sys
sys.path.insert(0, r'D:\wildanimal')
```

### Issue: "django.core.exceptions.AppRegistryNotReady"
**Fix:** Make sure `django.setup()` is called before importing models:
```python
import django
django.setup()  # Call this FIRST

from myapp.models import detection  # Then import models
```

### Issue: "no such table: myapp_detection"
**Fix:** Run migrations:
```bash
python manage.py migrate
```

### Issue: "DATABASES is improperly configured"
**Fix:** Verify `settings.py` has correct database configuration:
```python
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': os.path.join(BASE_DIR, 'db.sqlite3'),
    }
}
```

---

## Quick Reference

| Context | How to Use |
|---------|-----------|
| Django Views | Import directly, Django ready ✅ |
| Django Shell | Use `manage.py shell`, Django ready ✅ |
| Standalone Script | Add Django setup code or use helper script ✅ |
| Celery Task | Django configured in task context ✅ |
| Regular Script | Add Django setup OR use `ensure_django_configured()` ✅ |

---

## Testing

Run the provided test script to verify everything works:

```bash
python test_aimodule_setup.py
```

Expected output:
```
✅ Django configured successfully
✅ Can import Django models
✅ Successfully logged detection
✅ ALL TESTS COMPLETED
```

---

## Still Having Issues?

1. Check that `db.sqlite3` exists in `D:\wildanimal`
2. Verify `DJANGO_SETTINGS_MODULE` points to correct settings file
3. Run migrations: `python manage.py migrate`
4. Check environment variables aren't overridden
5. Try using `manage.py shell` to isolate the issue

For more help, refer to:
- [AIMODULE_SETUP_GUIDE.md](AIMODULE_SETUP_GUIDE.md)
- [Django Documentation](https://docs.djangoproject.com/)
