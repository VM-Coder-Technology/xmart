from typing import Any

from django.db import models
from django.db.models.signals import post_save
from django.dispatch import receiver
from user.models import User


class SellerProfile(models.Model):
    """Define seller profile schema."""

    user = models.ForeignKey("user.User", on_delete=models.CASCADE, unique=True)
    company = models.CharField(max_length=100, blank=True, null=True)
    location = models.CharField(max_length=100, blank=True, null=True)
    physical_address = models.TextField(blank=True, null=True)
    company_address = models.TextField(blank=True, null=True)
    company_url = models.URLField(blank=True)

    def __str__(self) -> str:
        """Define string representation for django admin"""
        return f"{self.user}"

    # @receiver(post_save, sender=User)
    # def create_seller_profile(sender, instance: User, created, **kwargs: Any) -> None:
    #     """"""
    #     pass
    
    @receiver(post_save, sender=User)
    # def create_seller_profile(sender, instance, created, **kwargs):
    def create_seller_profile(sender, instance: User, created, **kwargs: Any) -> None:
        print(f"User created: {created}, Role: {instance.role}")
        """Signal to create a SellerProfile when a new User is created"""
        if created and instance.role == 'Seller':
            SellerProfile.objects.create(user=instance)
            print("SellerProfile created successfully")
