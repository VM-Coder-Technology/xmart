"""Serializers for managing product categories."""
from rest_framework import serializers

from ..models import ProductCategory


class ProductCategorySerializer(serializers.ModelSerializer):
    """Serializer for product categories."""

    class Meta:
        model = ProductCategory
        fields = "__all__"
