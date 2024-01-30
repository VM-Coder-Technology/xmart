from django.db import models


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
