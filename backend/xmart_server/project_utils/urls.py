"""This module provides path for health check."""
from __future__ import annotations

from django.urls import path

from .views import status_and_version

urlpatterns = [path("health/", status_and_version)]
