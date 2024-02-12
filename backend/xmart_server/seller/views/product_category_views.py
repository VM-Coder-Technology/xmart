"""Module containing views for managing product-category."""

from typing import Any

from django.http import HttpRequest
from rest_framework import filters, viewsets
from rest_framework.exceptions import MethodNotAllowed
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework_simplejwt.authentication import JWTAuthentication

from ..models import ProductCategory
from ..serializers import ProductCategorySerializer


class ProductCategoryViewSet(viewsets.ModelViewSet):
    """View set for managing product-categories."""

    queryset = ProductCategory.objects.all()
    serializer_class = ProductCategorySerializer
    filter_backends = [filters.SearchFilter]
    search_fields = ["name"]
    authentication_classes = [JWTAuthentication]
    permission_classes = [IsAuthenticated]

    def destroy(self, request: HttpRequest, *args: Any, **kwargs: Any) -> Response:
        """Delete a product category."""
        raise MethodNotAllowed

    def update(self, request: HttpRequest, *args: Any, **kwargs: Any) -> Response:
        """Update a product category."""
        raise MethodNotAllowed
