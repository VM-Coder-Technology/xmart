"""This module define customer schema."""
from django.db import models


class CustomerAddress(models.Model):
    """Define customer profile schema."""

    customer = models.OneToOneField(
        "customer.CustomerProfile",
        on_delete=models.CASCADE,
        unique=True,
        help_text="User model",
    )
    is_default = models.BooleanField(default=False)
    reference1 = models.TextField(
        blank=True, null=True, help_text="Flat, House no., Building, Company, Apartment"
    )
    reference2 = models.TextField(
        blank=True, null=True, help_text="Area, Street, Sector, Village"
    )
    landmark = models.CharField(max_length=100, blank=True, null=True)
    city = models.CharField(max_length=100, blank=True, null=True)
    state = models.CharField(max_length=100, blank=True, null=True)
    district = models.CharField(
        max_length=100,
        default="Ghaziabad",
        editable=False,
        help_text="Field for district",
    )

    def __str__(self) -> models.CharField:
        """Define string representation for django admin."""
        return str(self.customer)
