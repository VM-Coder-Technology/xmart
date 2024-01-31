"""This module provides serializers for user."""
from datetime import timedelta

import django.contrib.auth.password_validation as validators
from django.core import exceptions
from django.utils import timezone
from project_utils.verification_email import send_verification_email
from rest_framework import serializers
from rest_framework_simplejwt.serializers import TokenObtainPairSerializer
from rest_framework_simplejwt.tokens import Token

from .models import Email_verification, User


class RegisterUserSerializer(serializers.ModelSerializer):
    """Provide models and fields."""

    password2 = serializers.CharField(style={"input_type": "password"}, write_only=True)

    class Meta:
        model = User
        fields = (
            "email",
            "password",
            "password2",
            "first_name",
            "last_name",
            "phone_number",
            "role",
            "country_code",
        )
        extra_kwargs = {"password": {"write_only": True}}

    def validate(self, attrs: dict) -> dict:
        """Validate password with first password."""
        password = attrs["password"]
        password2 = attrs.pop("password2")
        errors = {}
        try:
            if password != password2:
                raise serializers.ValidationError("Passwords do not match.")
            validators.validate_password(password=password)
        except exceptions.ValidationError as e:
            errors["password"] = list(e.messages)
        if errors:
            raise serializers.ValidationError(errors)

        return attrs

    def create(self, validated_data: dict) -> User:
        """Create user with email and password."""
        send_email = validated_data.pop("send_email", False)
        user = User.objects.create_user(
            **validated_data, username=validated_data["email"]
        )

        if send_email:
            self.create_email_verification(user)
        return user

    def create_email_verification(sender, instance: Email_verification) -> None:
        """Create email verification logic."""
        email_obj = Email_verification.objects.create(user=instance)
        send_verification_email(user=instance, token=email_obj.token)
        email_obj.expiration_time = timezone.now() + timedelta(minutes=90)
        email_obj.save()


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


class ResendActivationEmailSerializer(serializers.Serializer):
    """Define serializer for resend activation email."""

    email = serializers.EmailField(max_length=300, allow_null=False, allow_blank=False)


class UserSerializer(serializers.ModelSerializer):
    """Define user serializer."""

    class Meta:
        model = User
        fields = ["first_name", "last_name", "email", "phone_number", "country_code"]
        read_only_fields = ["email"]
