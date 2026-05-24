"""
PythonAnywhere WSGI template.

Copy the contents of this file into the WSGI configuration file shown in the
PythonAnywhere Web tab, then replace the placeholder values.
"""

import os
import sys
from pathlib import Path


USERNAME = "yourusername"
PROJECT_NAME = "PELEC305_Quiz3-main"
PROJECT_DIR = Path(f"/home/{USERNAME}/{PROJECT_NAME}")

if str(PROJECT_DIR) not in sys.path:
    sys.path.insert(0, str(PROJECT_DIR))

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "backend.settings")
os.environ["DJANGO_DEBUG"] = "False"
os.environ["DJANGO_ALLOWED_HOSTS"] = f"{USERNAME}.pythonanywhere.com"
os.environ["DJANGO_CSRF_TRUSTED_ORIGINS"] = f"https://{USERNAME}.pythonanywhere.com"
os.environ["CORS_ALLOWED_ORIGINS"] = "https://pelec-305-quiz3-six.vercel.app"

from django.core.wsgi import get_wsgi_application


application = get_wsgi_application()
