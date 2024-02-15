"""This module define payment schema."""

from django.db import models


class Payment(models.Model):
    """Define payment process schema."""

    customer = models.ForeignKey(
        "customer.CustomerProfile", on_delete=models.CASCADE, help_text="Customer model"
    )
    paid = models.BooleanField(default=False)
    Razorpay_payment_id = models.CharField(max_length=100, blank=False, null=False)
    product_data = models.JSONField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self) -> str:
        """Define string representation for django admin."""
        return f"{self.customer}"
