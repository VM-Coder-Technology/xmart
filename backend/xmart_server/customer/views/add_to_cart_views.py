"""This module define API's config for add to cart."""

from rest_framework import viewsets
from ..models import AddToCart
from ..serializers import AddToCartSerializer
from rest_framework.permissions import IsAuthenticated
from rest_framework_simplejwt.authentication import JWTAuthentication

class AddToCartViewSet(viewsets.ModelViewSet):
    queryset = AddToCart.objects.all()
    serializer_class = AddToCartSerializer
    authentication_classes = [JWTAuthentication]
    permission_classes = [IsAuthenticated]
