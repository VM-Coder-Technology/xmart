"""Module for registering the Product model with the Django admin panel."""

from django.contrib import admin
from seller.models import ProductSubCategory


class ProductSubCategoryAdmin(admin.ModelAdmin):
    """Customize model according to need."""

    list_display = [
        "name",
        "superuser",
        "soft_delete",
        "created_at",
        "product_category",
    ]
    filter_horizontal = ()
    list_filter = ["superuser", "product_category"]
    fieldsets = ()


admin.site.register(ProductSubCategory, ProductSubCategoryAdmin)
