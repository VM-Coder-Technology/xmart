"""Module for registering the Product model with the Django admin panel."""

from django.contrib import admin
from seller.models import ProductCategory


class ProductCategoryAdmin(admin.ModelAdmin):
    """Customize model according to need."""

    list_display = ["id", "name", "superuser", "is_active", "updated_at"]
    filter_horizontal = ()
    list_filter = ["superuser", "is_active"]
    fieldsets = ()


admin.site.register(ProductCategory, ProductCategoryAdmin)
