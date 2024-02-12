"""This module define product sub-category serializer."""
from rest_framework import serializers

from ..models import ProductSubCategory


class ProductSubCategorySerializer(serializers.ModelSerializer):
    """Define product sub-category serializer."""

    class Meta:
        model = ProductSubCategory
        fields = "__all__"
