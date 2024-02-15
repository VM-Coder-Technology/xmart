"""This module define API's config for product."""
from typing import Any

from django.http import HttpRequest, HttpResponse
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework import filters, status, viewsets
from rest_framework.response import Response

from ..models import Product
from ..permissions import IsSeller
from ..serializers import ProductSerializer


class ProductViewsets(viewsets.ModelViewSet):
    """List & Create a product instance."""

    queryset = Product.objects.filter(soft_delete=False)
    serializer_class = ProductSerializer
    permission_classes = [IsSeller]
    filter_backends = [
        DjangoFilterBackend,
        filters.SearchFilter,
    ]
    filterset_fields = [
        "product_sub_category",
        "product_sub_category__product_category",
    ]
    search_fields = ["name"]

    def check_and_update_object(self, request: HttpRequest) -> HttpResponse:
        """Check permissions and update object."""
        self.check_object_permissions(request, self.get_object())

    def partial_update(
        self, request: HttpRequest, *args: Any, **kwargs: Any
    ) -> Response:
        """Update a product."""
        self.check_and_update_object(request)
        serializer = self.get_serializer(
            self.get_object(), data=request.data, partial=True
        )
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data, status=status.HTTP_202_ACCEPTED)

    def destroy(self, request: HttpRequest, *args: Any, **kwargs: Any) -> Response:
        """Destroy method to delete a resource."""
        self.check_and_update_object(request)
        instance = self.get_object()
        instance.soft_delete = True
        instance.save()
        return Response(
            {"Product removed successfully."}, status=status.HTTP_204_NO_CONTENT
        )

    def update(self, request: HttpRequest, *args: Any, **kwargs: Any) -> Response:
        """Disable PUT requests."""
        return Response(
            {"message": "PUT method is not allowed"},
            status=status.HTTP_405_METHOD_NOT_ALLOWED,
        )
