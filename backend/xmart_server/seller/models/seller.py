"""This module define seller schema."""
from typing import Any

from django.db import models
from django.db.models.signals import post_save
from django.dispatch import receiver
from user.models import RoleEnum, User


class SellerProfile(models.Model):
    """Define seller profile schema."""

    user = models.OneToOneField("user.User", on_delete=models.CASCADE, unique=True)
    company = models.CharField(max_length=100, blank=True, null=True)
    location = models.CharField(max_length=100, blank=True, null=True)
    physical_address = models.TextField(blank=True, null=True)
    company_address = models.TextField(blank=True, null=True)
    company_url = models.URLField(blank=True)
    account_authorized = models.BooleanField(
        help_text="Flag to define if account is authorized", default=False
    )

    def __str__(self) -> str:
        """Define string representation for django admin."""
        return f"{self.user}"

    @receiver(post_save, sender=User)
    def create_seller_profile(
        sender, instance: User, created: bool, **kwargs: Any
    ) -> None:
        """Create a SellerProfile when a new User is created."""
        if created and instance.role.lower() == RoleEnum.SELLER.value:
            """Create a new seller profile for the user"""
            SellerProfile.objects.create(user=instance)
