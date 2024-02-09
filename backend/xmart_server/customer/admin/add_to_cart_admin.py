"""Define admin panel for customer."""

from customer.models import AddToCart
from django.contrib import admin


class AddToCart_Admin(admin.ModelAdmin):
    """Customize model according to need."""

    list_display = [
        "id",
        "customer",
        # "product",
    ]
    filter_horizontal = ()
    list_filter = ["customer"]
    fieldsets = ()


admin.site.register(AddToCart, AddToCart_Admin)
