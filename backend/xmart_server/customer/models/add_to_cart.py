"""This module define add to cart schema."""

from django.db import models
from django.dispatch import receiver
from django.db.models.signals import post_save
from customer.models import CustomerProfile
from seller.models import Product

class AddToCart(models.Model):
    """Define add to cart schema."""

    customer = models.ForeignKey("customer.CustomerProfile", on_delete=models.CASCADE, help_text="Customer model")
    product = models.ForeignKey("seller.Product", on_delete=models.CASCADE, help_text="Product model")
   # final_prize = models.IntegerField(blank=False, null=False)

    def __str__(self) -> str:
        """Define string representation for django admin."""
        return f"{self.customer}"
    

    @receiver(post_save, sender=CustomerProfile)
    def create_cart_for_new_customer(sender, instance, created, **kwargs):
        """Create AddToCart object for new customer."""
        if created:
            default_product = Product.objects.first()
            AddToCart.objects.create(customer=instance, product=default_product)
        