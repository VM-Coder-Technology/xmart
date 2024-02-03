"""Defines models for product types."""

from django.db import models


class ProductCategory(models.Model):
    """A model representing the types or categories of products."""

    superuser = models.ForeignKey("user.User", on_delete=models.DO_NOTHING)
    name = models.CharField(max_length=100, unique=True)
    description = models.TextField(blank=True, null=True)
    image = models.ImageField(upload_to="media/product/category", blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        """Return a string representation of the product type."""
        return self.name
