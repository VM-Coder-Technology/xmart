"""Migration operations for add to cart operations."""

from customer.models import AddToCart
from rest_framework import serializers


class AddToCartSerializer(serializers.ModelSerializer):
    """Serializer for the Add to cart model."""

    class Meta:
        model = AddToCart
        fields = ["id", "customer", "product"]
