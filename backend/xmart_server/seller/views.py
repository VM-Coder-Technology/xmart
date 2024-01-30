"""This module define API's config for seller"""
from rest_framework import viewsets
from rest_framework.exceptions import MethodNotAllowed
from rest_framework.permissions import IsAuthenticated
from rest_framework_simplejwt.authentication import JWTAuthentication

from .models.seller import SellerProfile
from .permission import IsSeller
from .serializers import SellerProfileSerializer


class SellerProfile(viewsets.ModelViewSet):
    """Retrieve or update a seller profile instance."""

    queryset = SellerProfile.objects.all()
    authentication_classes = [JWTAuthentication]
    serializer_class = SellerProfileSerializer
    permission_classes = [IsSeller, IsAuthenticated]
    pagination_class = None

    def perform_create(self, serializer: SellerProfileSerializer) -> MethodNotAllowed:
        """Restrict seller profile creation through api."""
        raise MethodNotAllowed("POST")

    def get_object(self) -> SellerProfile:
        """Get seller profile object."""
        queryset = self.get_queryset()
        obj = queryset.get(user=self.request.user)
        return obj

    def __delete__(self, instance: SellerProfile) -> MethodNotAllowed:
        """Restrict seller profile delete through api."""
        raise MethodNotAllowed("DELETE")

    def list(self, request, *args, **kwargs):
        raise MethodNotAllowed("GET")
