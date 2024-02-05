"""Migration operations for customer operations."""

from rest_framework import serializers

from ..models import CustomerAddress


class CustomerAddressSerializer(serializers.ModelSerializer):
    """Serializer for the Product model."""

    class Meta:
        model = CustomerAddress
        fields = "__all__"
