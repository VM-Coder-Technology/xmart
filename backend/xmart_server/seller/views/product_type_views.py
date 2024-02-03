"""This module contains views related to product types."""
from typing import Any

from django.http import HttpRequest
from rest_framework import viewsets
from rest_framework.exceptions import MethodNotAllowed
from rest_framework_simplejwt.authentication import JWTAuthentication

from ..models import ProductCategory
from ..serializers import ProductCategorySerializer


class ProductCategoryViewset(viewsets.ModelViewSet):
    """Define product category API set."""

    queryset = ProductCategory.objects.all()
    serializer_class = ProductCategorySerializer
    authentication_classes = [JWTAuthentication]

    def perform_update(self, serializer: ProductCategorySerializer) -> MethodNotAllowed:
        """Restrict update method."""
        raise MethodNotAllowed

    def perform_destroy(
        self, request: HttpRequest, *args: Any, **kwargs: Any
    ) -> MethodNotAllowed:
        """Restrict delete method."""
        raise MethodNotAllowed
