"""Models for apps."""

from django.apps import AppConfig


class ProjectUtilsConfig(AppConfig):
    """AppConfig for configuring the project_utils app."""

    default_auto_field = "django.db.models.BigAutoField"
    name = "project_utils"
