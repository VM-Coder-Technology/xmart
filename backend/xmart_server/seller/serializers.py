"""Migration operations for seller operations."""
from typing import Any

from rest_framework import serializers
from user.serializers import UserSerializer

from .models.seller import SellerProfile


class SellerProfileSerializer(serializers.ModelSerializer):
    """Define seller profile serializer."""

    user = UserSerializer()

    class Meta:
        model = SellerProfile
        fields = "__all__"

    def save(self, **kwargs: Any) -> SellerProfile:
        """Override serializer method."""
        user_data = self.validated_data.pop("user", {})
        seller_instance = super().save(**kwargs)

        if user_data:
            user_instance = seller_instance.user
            for key, value in user_data.items():
                setattr(user_instance, key, value)
            user_instance.save()

        return seller_instance
