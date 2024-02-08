"""Defines models for product sub category."""

from typing import Any, Optional

from django.core.exceptions import PermissionDenied
from django.db import models


class ProductSubCategory(models.Model):
    """A model representing the sub categories of products."""

    superuser = models.ForeignKey(
        "user.User", on_delete=models.CASCADE
    )  # on_delete=models.DO_NOTHING
    product_category = models.ForeignKey(
        "seller.ProductCategory", on_delete=models.CASCADE
    )  # on_delete=models.DO_NOTHING
    name = models.CharField(max_length=100, unique=True)
    description = models.TextField(blank=True, null=True)
    image = models.ImageField(
        upload_to="media/product/sub_category", blank=True, null=True
    )
    soft_delete = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        """Return a string representation of the product type."""
        return self.name

    def save(self, *args: Any, **kwargs: Any) -> None:
        """Save the product subcategory instance."""
        if self.superuser.is_superuser:
            super(ProductSubCategory, self).save(*args, **kwargs)
        else:
            raise PermissionDenied("Only superusers are allowed to save this instance")

    def delete(self, using: Optional[str] = None, keep_parents: bool = False) -> None:
        """Handle soft deletion when a superuser tries to delete."""
        if self.superuser.is_superuser:
            # print(f"The superuser '{self.superuser}' is attempting to delete the instance.")
            self.soft_delete = True
            self.save()
        else:
            raise PermissionDenied(
                "Only superusers are allowed to delete this instance"
            )
