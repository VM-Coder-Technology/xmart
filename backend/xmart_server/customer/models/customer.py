"""This module define customer schema."""
from typing import Any

from django.db import models
from django.db.models.signals import post_save
from django.dispatch import receiver
from user.models import RoleEnum, User


class CustomerProfile(models.Model):
    """Define customer profile schema."""

    user = models.OneToOneField(
        "user.User", on_delete=models.CASCADE, unique=True, help_text="User model"
    )

    def __str__(self) -> str:
        """Define string representation for django admin."""
        return f"{self.user}"

    @receiver(post_save, sender=User)
    def create_customer_profile(
        sender, instance: User, created: bool, **kwargs: Any
    ) -> None:
        """Create a CustomerProfile when a new User is created."""
        if created and instance.role.lower() == RoleEnum.CUSTOMER.value:
            """Create a new customer profile for the user"""
            CustomerProfile.objects.create(user=instance)
