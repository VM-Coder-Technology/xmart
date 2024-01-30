"""This module define API's config for seller"""

from rest_framework import generics
from rest_framework.permissions import IsAuthenticated
from rest_framework_simplejwt.authentication import JWTAuthentication
from .models.seller import SellerProfile
from .permission import IsSeller
from .serializers import SellerProfileSerializer


class SellerProfileView(generics.RetrieveUpdateAPIView):
    """Retrieve or update a seller profile instance."""

    queryset = SellerProfile.objects.all()
    authentication_classes = [JWTAuthentication]
    serializer_class = SellerProfileSerializer
    permission_classes = [IsSeller, IsAuthenticated]
    pagination_class = None

    def get_object(self) -> SellerProfile:
        """Get seller profile object."""
        queryset = self.get_queryset()
        obj = queryset.get(user=self.request.user)
        return obj
    
    # def perform_update(self, serializer):
    #     serializer.save(user=self.request.user)
