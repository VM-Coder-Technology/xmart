"""Module containing views for managing product sub-categories."""

from typing import Any

from django.http import HttpRequest
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework import filters, viewsets
from rest_framework.exceptions import MethodNotAllowed
from rest_framework.response import Response

from ..models import ProductSubCategory
from ..serializers import ProductSubCategorySerializer


class ProductSubCategoryViewSet(viewsets.ModelViewSet):
    """View set for managing product sub-categories."""

    serializer_class = ProductSubCategorySerializer
    queryset = ProductSubCategory.objects.all()
    filter_backends = [
        DjangoFilterBackend,
        filters.SearchFilter,
    ]

    search_fields = ["name"]
    filterset_fields = ["product_category"]

    def destroy(self, request: HttpRequest, *args: Any, **kwargs: Any) -> Response:
        """Destroy a product sub category."""
        raise MethodNotAllowed

    def update(self, request: HttpRequest, *args: Any, **kwargs: Any) -> Response:
        """Update a product sub category."""
        raise MethodNotAllowed
