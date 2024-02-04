"""Module containing views for managing product sub-categories."""

from django_filters.rest_framework import DjangoFilterBackend
from rest_framework import filters, viewsets
from rest_framework.permissions import IsAuthenticated
from rest_framework_simplejwt.authentication import JWTAuthentication

from ..models import ProductSubCategory
from ..serializers import ProductSubCategorySerializer


class ProductSubCategoryViewSet(viewsets.ModelViewSet):
    """View set for managing product sub-categories."""

    serializer_class = ProductSubCategorySerializer
    queryset = ProductSubCategory.objects.all()
    filter_backends = [
        DjangoFilterBackend,
        filters.SearchFilter,
    ]
    search_fields = ["name"]
    filterset_fields = ["product_category"]
    authentication_classes = [JWTAuthentication]
    permission_classes = [IsAuthenticated]
