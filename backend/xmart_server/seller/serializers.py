from rest_framework import serializers

from .models.seller import SellerProfile


class SellerProfileSerializer(serializers.ModelSerializer):
    class Meta:
        model = SellerProfile
        fields = [
            "company",
            "location",
            "physical_address",
            "company_address",
            "company_url",
        ]
