"""Module for registering the Product model with the Django admin panel."""

from django.contrib import admin
from seller.models import ProductCategory


class ProductCategoryAdmin(admin.ModelAdmin):
    """Customize model according to need."""

    list_display = ["name", "superuser", "soft_delete", "created_at"]
    filter_horizontal = ()
    list_filter = ["superuser"]
    fieldsets = ()


admin.site.register(ProductCategory, ProductCategoryAdmin)
