"""This module define API's config for product."""
from typing import Any

from django.http import HttpRequest
from rest_framework import permissions, status, viewsets
from rest_framework.response import Response
from rest_framework_simplejwt.authentication import JWTAuthentication

from ..models import Product
from ..permissions import IsSeller
from ..serializers import ProductSerializer


class ProductViewsets(viewsets.ModelViewSet):
    """List & Create a product instance."""

    queryset = Product.objects.filter(soft_delete=False)
    serializer_class = ProductSerializer
    authentication_classes = [JWTAuthentication]
    permission_classes = [permissions.IsAuthenticated, IsSeller]

    def destroy(self, request: HttpRequest, *args: Any, **kwargs: Any) -> Response:
        """Destroy method to delete a resource."""
        instance = self.get_object()
        instance.soft_delete = True
        instance.save()
        return Response(
            {"Product removed successfully."}, status=status.HTTP_204_NO_CONTENT
        )
