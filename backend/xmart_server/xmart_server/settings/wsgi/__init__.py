"""WSGI config for Xmart chain project."""
from __future__ import annotations

import os

from django.core.wsgi import get_wsgi_application
from xmart_server.settings.wsgi.health_check import health_check

os.environ.setdefault(
    "DJANGO_SETTINGS_MODULE", f"xmart_server.settings.{os.environ.get('ENV_NAME')}"
)
application = get_wsgi_application()
application = health_check(application, "/health")
