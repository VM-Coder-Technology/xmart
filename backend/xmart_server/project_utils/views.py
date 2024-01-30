"""Views for health check API."""
from __future__ import annotations

from django.conf import settings
from django.http import HttpRequest, response


def status_and_version(request: HttpRequest) -> response.JsonResponse:
    """Return status of project and BUILD version."""
    return response.JsonResponse({"status": "OK", "version": settings.BUILD_SHA})
