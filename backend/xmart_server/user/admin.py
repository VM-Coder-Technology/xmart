"""Module for registering models with the Django admin site."""
from django.contrib import admin

from .models import Email_verification, User


class User_Admin(admin.ModelAdmin):
    """Admin configuration for the User model."""

    list_display = [
        "id",
        "username",
        "email",
        "account_verified",
        "role",
        "logged_in",
    ]
    filter_horizontal = ()
    list_filter = ["role", "email", "account_verified"]
    fieldsets = ()


admin.site.register(User, User_Admin)
admin.site.register(Email_verification)
