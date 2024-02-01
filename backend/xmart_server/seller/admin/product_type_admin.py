"""Module for registering the Product model with the Django admin panel."""

from django.contrib import admin
from seller.models import ProductType


class ProductTypeAdmin(admin.ModelAdmin):
    """Customize model according to need."""

    list_display = ["name", "superuser", "created_at"]
    filter_horizontal = ()
    list_filter = ["superuser"]
    fieldsets = ()


admin.site.register(ProductType, ProductTypeAdmin)
