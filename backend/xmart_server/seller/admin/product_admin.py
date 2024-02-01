"""Module for registering the Product model with the Django admin panel."""

from django.contrib import admin
from seller.models import Product


class ProductAdmin(admin.ModelAdmin):
    """Customize model according to need."""

    list_display = [
        "name",
        "product_type",
        "price",
        "stock",
        "active",
        "created_at",
        "updated_at",
    ]
    filter_horizontal = ()
    list_filter = ["product_type", "created_at", "updated_at"]
    fieldsets = ()


admin.site.register(Product, ProductAdmin)
