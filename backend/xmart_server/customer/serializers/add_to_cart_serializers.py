"""Migration operations for add to cart operations."""

from rest_framework import serializers
from customer.models import AddToCart

class AddToCartSerializer(serializers.ModelSerializer):
    """Serializer for the Add to cart model."""
    class Meta:
        model = AddToCart
        fields = ['id', 'customer', 'product']
        