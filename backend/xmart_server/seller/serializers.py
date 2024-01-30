from rest_framework import serializers

from .models.seller import SellerProfile


class SellerProfileSerializer(serializers.ModelSerializer):
    """Define seller profile serializer."""

    class Meta:
        model = SellerProfile
        fields = "__all__"

    def to_representation(self, instance: SellerProfile) -> dict:
        """Add user subjective fields"""
        representation = super().to_representation(instance)
        representation["first_name"] = instance.user.first_name
        representation["last_name"] = instance.user.last_name
        return representation
