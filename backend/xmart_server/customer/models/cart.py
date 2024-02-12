"""This module define add to cart schema."""

from typing import Any

from django.db import models
from django.db.models.signals import post_save
from django.dispatch import receiver

from .customer import CustomerProfile


class Cart(models.Model):
    """Define add to cart schema."""

    customer = models.OneToOneField(
        "customer.CustomerProfile",
        on_delete=models.DO_NOTHING,
        help_text="Customer model",
    )
    product = models.ManyToManyField(
        "seller.Product", help_text="Product model", blank=True
    )
    total_price = models.IntegerField(default=0)

    def __str__(self) -> str:
        """Define string representation for django admin."""
        return f"{self.customer}"

    @receiver(post_save, sender=CustomerProfile)
    def create_cart_for_new_customer(
        sender, instance: CustomerProfile, created: bool, **kwargs: Any
    ) -> None:
        """Create AddToCart object for new customer."""
        if created:
            Cart.objects.create(customer=instance)

    def update_total_price(instance) -> None:
        """Update total_price field when products are added or removed."""
        query = instance.product.all()
        # Calculate the total price based on the products in the cart
        total_price = sum(product.price for product in query)
        instance.total_price = total_price
        instance.save()
