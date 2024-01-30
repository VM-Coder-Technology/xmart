from django.db import models


class SellerProfile(models.Model):
    """Define seller profile schema."""

    user = models.ForeignKey("user.User", on_delete=models.CASCADE, unique=True)
    company = models.CharField(max_length=100)
    location = models.CharField(max_length=100)
    physical_address = models.TextField()
    company_address = models.TextField()
    company_url = models.URLField(blank=True)

    def __str__(self) -> str:
        """Define string representation for django admin"""
        return f"{self.user}"
