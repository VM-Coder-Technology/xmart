"""This module define API's config for add to cart."""
from typing import Any

from django.http import HttpRequest
from rest_framework import status, viewsets
from rest_framework.exceptions import MethodNotAllowed
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework_simplejwt.authentication import JWTAuthentication

from ..models import Cart
from ..serializers import AddToCartSerializer


class AddToCartViewSet(viewsets.ModelViewSet):
    """This module define for Add to cart API."""

    queryset = Cart.objects.all()
    serializer_class = AddToCartSerializer
    authentication_classes = [JWTAuthentication]
    permission_classes = [IsAuthenticated]

    def get_object(self) -> Cart:
        """Override get object method."""
        return Cart.objects.get(customer__user=self.request.user)

    def list(self, request: HttpRequest, *args: Any, **kwargs: Any) -> Response:
        """Handle GET request for list of objects."""
        queryset = self.get_object()
        serializer = self.get_serializer(queryset)
        return Response(serializer.data, status=status.HTTP_200_OK)

    def create(
        self, request: HttpRequest, *args: Any, **kwargs: Any
    ) -> MethodNotAllowed:
        """Override post method."""
        raise MethodNotAllowed("POST")

    def update(
        self, request: HttpRequest, *args: Any, **kwargs: Any
    ) -> MethodNotAllowed:
        """Handle PUT request."""
        raise MethodNotAllowed("PUT")

    def partial_update(
        self, request: HttpRequest, *args: Any, **kwargs: Any
    ) -> Response:
        """Handle PATCH request."""
        instance = self.get_object()
        serializer = self.get_serializer(instance, data=request.data, partial=True)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        Cart.update_total_price(instance)
        return Response(serializer.data, status=status.HTTP_200_OK)

    def retrieve(
        self, request: HttpRequest, *args: Any, **kwargs: Any
    ) -> MethodNotAllowed:
        """Override retrieve method."""
        raise MethodNotAllowed("GET")

    def destroy(self, request: HttpRequest, *args: Any, **kwargs: Any) -> Response:
        """Override destroy method."""
        instance = self.get_object()
        instance.product.clear()
        instance.total_price = 0
        instance.save()
        return Response(
            {"Cart reset successfully."}, status=status.HTTP_205_RESET_CONTENT
        )
