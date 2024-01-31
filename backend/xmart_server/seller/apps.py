"""This module represents app config."""
from django.apps import AppConfig


class SellerConfig(AppConfig):
    """Define seller app config."""

    default_auto_field = "django.db.models.BigAutoField"
    name = "seller"
