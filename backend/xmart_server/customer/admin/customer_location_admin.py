"""Define admin panel for customer."""
from customer.models import CustomerAddress
from django.contrib import admin


class CustomerAddress_Admin(admin.ModelAdmin):
    """Customize model according to need."""

    list_display = [
        "id",
        "customer",
    ]
    filter_horizontal = ()
    list_filter = ["customer"]
    fieldsets = ()


admin.site.register(CustomerAddress, CustomerAddress_Admin)
