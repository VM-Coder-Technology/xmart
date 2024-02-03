from rest_framework import serializers

from ..models import ProductSubCategory


class ProductSubCategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = ProductSubCategory
        fields = "__all__"
