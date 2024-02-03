# from rest_framework import filters
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework import viewsets
from rest_framework_simplejwt.authentication import JWTAuthentication

from ..models import ProductSubCategory
from ..serializers import ProductSubCategorySerializer


class ProductSubCategoryViewSet(viewsets.ModelViewSet):
    serializer_class = ProductSubCategorySerializer
    queryset = ProductSubCategory.objects.all()
    # filter_backends = [filters.SearchFilter]
    filter_backends = [DjangoFilterBackend]
    search_fields = ["name"]
    authentication_classes = [JWTAuthentication]
