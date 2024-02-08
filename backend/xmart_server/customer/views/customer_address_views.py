"""This module define API's config for customer address."""
from typing import Any

from django.http import HttpRequest
from rest_framework import viewsets
from rest_framework.exceptions import MethodNotAllowed
from rest_framework.permissions import IsAuthenticated
from rest_framework_simplejwt.authentication import JWTAuthentication

from ..models import CustomerAddress
from ..permissions import IsCustomer
from ..serializers import CustomerAddressSerializer


class CustomerAddressViewSet(viewsets.ModelViewSet):
    """List & Create a customer address instance."""

    queryset = CustomerAddress.objects.all()
    serializer_class = CustomerAddressSerializer
    authentication_classes = [JWTAuthentication]
    permission_classes = [IsAuthenticated, IsCustomer]

    def destroy(
        self, request: HttpRequest, *args: Any, **kwargs: Any
    ) -> MethodNotAllowed:
        """Handle the HTTP DELETE request to delete a customer address."""
        raise MethodNotAllowed
