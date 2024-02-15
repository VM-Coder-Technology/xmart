"""Module for registering the Product model with the Django admin panel."""

from django.contrib import admin
from seller.models import Product


class ProductAdmin(admin.ModelAdmin):
    """Customize model according to need."""

    list_display = [
        "id",
        "name",
        "product_sub_category",
        "price",
        "stock",
        "soft_delete",
        "seller",
        "updated_at",
    ]
    filter_horizontal = ()
    list_filter = ["product_sub_category", "active", "seller", "soft_delete"]
    fieldsets = ()


admin.site.register(Product, ProductAdmin)
