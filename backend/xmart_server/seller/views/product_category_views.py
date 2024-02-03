from rest_framework import filters, viewsets
from rest_framework_simplejwt.authentication import JWTAuthentication

from ..models import ProductCategory
from ..serializers import ProductCategorySerializer


class ProductCategoryViewSet(viewsets.ModelViewSet):
    queryset = ProductCategory.objects.all()
    serializer_class = ProductCategorySerializer
    filter_backends = [filters.SearchFilter]
    search_fields = ["name"]
    authentication_classes = [JWTAuthentication]
