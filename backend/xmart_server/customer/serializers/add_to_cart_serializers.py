"""Migration operations for add to cart operations."""

from customer.models import Cart
from rest_framework import serializers


class AddToCartSerializer(serializers.ModelSerializer):
    """Serializer for the Add to cart model."""

    class Meta:
        model = Cart
        fields = "__all__"
