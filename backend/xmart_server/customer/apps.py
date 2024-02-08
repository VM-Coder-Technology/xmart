"""Apps for the customer app."""
from django.apps import AppConfig


class CustomerConfig(AppConfig):
    """Django application configuration for the customer app."""

    default_auto_field = "django.db.models.BigAutoField"
    name = "customer"
