"""Define admin panel for seller."""
from django.contrib import admin
from seller.models import SellerProfile


class SellerProfile_Admin(admin.ModelAdmin):
    """Customize model according to need."""

    list_display = [
        "id",
        "user",
        "company",
        "account_authorized",
    ]
    filter_horizontal = ()
    list_filter = ["user", "company", "account_authorized"]
    fieldsets = ()


admin.site.register(SellerProfile, SellerProfile_Admin)
# account_authorized=True,
