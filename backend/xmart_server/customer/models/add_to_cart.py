"""This module define add to cart schema."""

from customer.models import CustomerProfile
from django.db import models
from django.db.models.signals import post_save
from django.dispatch import receiver


class AddToCart(models.Model):
    """Define add to cart schema."""

    customer = models.OneToOneField(
        "customer.CustomerProfile",
        on_delete=models.DO_NOTHING,
        help_text="Customer model",
    )
    product = models.ManyToManyField("seller.Product", blank=True)
    total_price = models.IntegerField(default=0)

    # created , updated

    def __str__(self) -> str:
        """Define string representation for django admin."""
        return f"{self.customer}"

    @receiver(post_save, sender=CustomerProfile)
    def create_cart_for_customer(sender, instance, created, **kwargs):
        """Create AddToCart object for new customer."""
        if created:
            AddToCart.objects.create(customer=instance)
