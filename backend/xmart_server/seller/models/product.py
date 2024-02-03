"""Defines models for products."""

from django.db import models


class Product(models.Model):
    """A model representing individual products."""

    seller = models.ForeignKey("user.User", on_delete=models.DO_NOTHING)
    name = models.CharField(max_length=255)
    product_category = models.ForeignKey(
        "seller.ProductSubCategory", on_delete=models.DO_NOTHING
    )
    price = models.IntegerField(blank=False, null=False)
    stock = models.IntegerField(blank=False, null=False)
    description = models.TextField(blank=True, null=True)
    active = models.BooleanField(default=True)
    soft_delete = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        """Return a string representation of the product type."""
        return self.name
