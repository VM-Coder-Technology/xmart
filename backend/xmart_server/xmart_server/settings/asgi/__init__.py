"""ASGI config for Xmart chain project."""
from __future__ import annotations

import os

from django.core.asgi import get_asgi_application
from xmart_server.settings.asgi.health_check import health_check

os.environ.setdefault(
    "DJANGO_SETTINGS_MODULE", f"xmart_server.settings.{os.environ.get('ENV_NAME')}"
)
# application=health_check(application, "/health")
application = get_asgi_application()
application = health_check(application, "/health/")
