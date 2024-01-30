"""This module provides swagger UI configuration."""
from __future__ import annotations

from drf_yasg import openapi
from drf_yasg.views import get_schema_view
from rest_framework import permissions

# Create a schema view for the Xmart API
schema_view = get_schema_view(
    openapi.Info(
        title="Xmart API",
        default_version="v1",
        description="API documentation for the Xmart application.",
        terms_of_service="https://www.google.com/policies/terms/",
        contact=openapi.Contact(email="daminikhule30@gmail.com"),
        license=openapi.License(name="BSD License"),
    ),
    public=True,
    permission_classes=(permissions.AllowAny,),
)
