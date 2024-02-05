"""Migration operations for customer operations."""

from rest_framework import serializers

from ..models import CustomerProfile


class CustomerSerializer(serializers.ModelSerializer):
    """Serializer for the Product model."""

    class Meta:
        model = CustomerProfile
        fields = "__all__"
