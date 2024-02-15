"""Migration operations for payment operations."""
from rest_framework import serializers

from ..models import Payment


class PaymentSerializer(serializers.ModelSerializer):
    """Serializer for the Add to cart model."""

    class Meta:
        model = Payment
        fields = "__all__"
