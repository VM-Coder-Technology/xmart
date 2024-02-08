"""This module define API's config for seller."""

from typing import Any

from django.http import HttpRequest
from rest_framework import generics, status
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework_simplejwt.authentication import JWTAuthentication

from ..models.seller import SellerProfile
from ..permissions import IsSeller
from ..serializers import SellerProfileSerializer


class SellerProfileView(generics.RetrieveUpdateAPIView):
    """Retrieve or update a seller profile instance."""

    queryset = SellerProfile.objects.all()
    authentication_classes = [JWTAuthentication]
    serializer_class = SellerProfileSerializer
    permission_classes = [IsSeller, IsAuthenticated]

    def get_object(self) -> SellerProfile:
        """Get seller profile object."""
        queryset = self.get_queryset()
        obj = queryset.get(user=self.request.user)
        return obj

    def retrieve(self, request: HttpRequest, *args: Any, **kwargs: Any) -> Response:
        """Retrieve a seller profile."""
        instance = self.get_object()
        if instance.account_authorized:
            serializer = self.get_serializer(instance)
            return Response(serializer.data)
        else:
            return Response(
                {"message": "Seller account is not authorized."},
                status=status.HTTP_403_FORBIDDEN,
            )
