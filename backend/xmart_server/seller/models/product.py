"""Defines models for products."""

from django.db import models
from django.db.models import CharField


class Product(models.Model):
    """A model representing individual products."""

    seller = models.ForeignKey("seller.SellerProfile", on_delete=models.DO_NOTHING)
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
    image = models.ImageField(upload_to="media/product/", blank=True, null=True)

    def __str__(self) -> CharField:
        """Return a string representation of the product type."""
        return self.name
