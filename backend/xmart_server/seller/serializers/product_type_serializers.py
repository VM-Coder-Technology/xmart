"""This module define product category serializer."""
from rest_framework import serializers

from ..models import ProductCategory


class ProductCategorySerializer(serializers.ModelSerializer):
    """Define product category serializer."""

    class Meta:
        model = ProductCategory
        fields = "__all__"
