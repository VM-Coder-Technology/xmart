"""Define admin panel for customer."""
from customer.models import CustomerProfile
from django.contrib import admin


class CustomerProfile_Admin(admin.ModelAdmin):
    """Customize model according to need."""

    list_display = [
        "id",
        "user",
    ]
    filter_horizontal = ()
    list_filter = ["user"]
    fieldsets = ()


admin.site.register(CustomerProfile, CustomerProfile_Admin)
