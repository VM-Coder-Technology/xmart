"""Module for registering the Product model with the Django admin panel."""

from django.contrib import admin
from seller.models import Product


class ProductTypeAdmin(admin.ModelAdmin):
    """Customize model according to need."""

    list_display = ["name", "description", "created_at", "superuser"]
    filter_horizontal = ()
    list_filter = ("created_at", "user")
    fieldsets = ()


admin.site.register(Product, ProductTypeAdmin)
