"""Define admin panel for seller."""
from django.contrib import admin
from seller.models import SellerProfile
from seller.models import Product, ProductType

class SellerProfile_Admin(admin.ModelAdmin):
    """Customize model according to need."""

    list_display = [
        "id",
        "user",
        "company",
    ]
    filter_horizontal = ()
    list_filter = ["user", "company"]
    fieldsets = ()


admin.site.register(SellerProfile, SellerProfile_Admin)
admin.site.register(Product)
admin.site.register(ProductType)
