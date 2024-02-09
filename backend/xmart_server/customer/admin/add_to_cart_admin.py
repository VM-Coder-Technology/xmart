"""Define admin panel for customer."""

from customer.models import Cart
from django.contrib import admin


class Cart_Admin(admin.ModelAdmin):
    """Customize model according to need."""

    list_display = ["id", "customer", "total_price"]
    filter_horizontal = ()
    list_filter = ["customer"]
    fieldsets = ()


admin.site.register(Cart, Cart_Admin)
