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

# class SellerProfileSerializer(serializers.ModelSerializer):
#     """Define seller profile serializer."""

#     first_name = serializers.CharField(source='user.first_name', required=True)
#     last_name = serializers.CharField(source='user.last_name', required=True)

#     class Meta:
#         model = SellerProfile
#         fields = ['id', 'user', 'company', 'location', 'physical_address', 'company_address', 'company_url', 'first_name', 'last_name']

#     def update(self, instance, validated_data):
#         user_data = validated_data.pop('user', {})
#         instance = super().update(instance, validated_data)
#         user = instance.user
#         user.first_name = user_data.get('first_name', user.first_name)
#         user.last_name = user_data.get('last_name', user.last_name)
#         user.save()
#         return instance
