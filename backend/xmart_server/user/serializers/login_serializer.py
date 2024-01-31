"""This module define login serializer utility."""
from rest_framework import serializers
from rest_framework_simplejwt.serializers import TokenObtainPairSerializer
from rest_framework_simplejwt.tokens import Token
from user.models import User


class UserLoginSerializer(TokenObtainPairSerializer):
    """Define user login flow."""

    email = serializers.CharField(max_length=255)
    password = serializers.CharField(max_length=255)
    username_field = User.EMAIL_FIELD

    @classmethod
    def get_token(cls, user: User) -> Token:
        """Add role to JWT token created."""
        token = super().get_token(user)
        token["role"] = user.role
        return token

    def validate(self, data: dict) -> dict:
        """Validate the user data."""
        email = data.get("email")
        password = data.get("password")

        if email is None:
            raise serializers.ValidationError("An email address is required to log in.")
        if password is None:
            raise serializers.ValidationError("A password is required to log in.")

        validate_data = super().validate(data)
        user = self.user
        if not user.account_verified:
            raise serializers.ValidationError("Unverified account")
        user.logged_in = True
        user.save()
        return validate_data
