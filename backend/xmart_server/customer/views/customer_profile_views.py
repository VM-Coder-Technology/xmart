"""This module define API's config for product."""


from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated
from rest_framework_simplejwt.authentication import JWTAuthentication

from ..models import CustomerProfile
from ..permissions import IsCustomer
from ..serializers import CustomerSerializer


class CustomerProfileView(viewsets.ModelViewSet):
    """List & Create a product instance."""

    queryset = CustomerProfile.objects.all()
    serializer_class = CustomerSerializer
    authentication_classes = [JWTAuthentication]
    permission_classes = [IsCustomer, IsAuthenticated]
