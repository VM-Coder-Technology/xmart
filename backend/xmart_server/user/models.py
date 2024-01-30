"""Models for user."""
import uuid
from datetime import timedelta

from django.contrib.auth import get_user_model
from django.contrib.auth.models import AbstractUser
from django.db import models
from django.utils import timezone
from project_utils.verification_email import send_verification_email

from .enums.role_enum import RoleEnum


class User(AbstractUser):
    """Provide fields for User Model."""

    id = models.AutoField(primary_key=True)
    phone_number = models.BigIntegerField(
        blank=True, help_text="User phone number", null=True
    )
    country_code = models.CharField(
        max_length=3, help_text="Country Code", blank=False, null=False
    )
    role = models.CharField(
        choices=((role.value, role.name) for role in RoleEnum),
        help_text="Choice for role.",
        max_length=20,
    )
    #email = models.EmailField(unique=True, blank=False, null=False, editable=False)
    USERNAME_FIELD = "email"  # e.g: "username", "email"
    EMAIL_FIELD = "email"
    logged_in = models.BooleanField(
        default=False, help_text="Flag to define user is login"
    )
    account_verified = models.BooleanField(
        help_text="Flag to define is account is verified", default=False
    )
    REQUIRED_FIELDS = ["username"]


class Email_verification(models.Model):
    """Define class for email verification process."""

    user = models.ForeignKey(
        "user.User", on_delete=models.CASCADE, help_text="Attach user model"
    )
    token = models.UUIDField(
        default=uuid.uuid4, editable=False, unique=True, help_text="Unique token"
    )
    verified = models.BooleanField(default=False, help_text="Verification field")
    expiration_time = models.DateTimeField(
        help_text="Expiration time for the verification link", null=True, blank=True
    )

    def resend_email_verification(user: get_user_model) -> None:
        """Resend email to verify."""
        email_obj = Email_verification.objects.create(user=user)
        send_verification_email(user=user, token=email_obj.token)
        email_obj.expiration_time = timezone.now() + timedelta(minutes=3)
        email_obj.save()
