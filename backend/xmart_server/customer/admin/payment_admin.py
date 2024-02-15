"""Define admin panel for payment process."""
from customer.models import Payment
from django.contrib import admin


class PaymentAdmin(admin.ModelAdmin):
    """Customize model according to need."""

    list_display = ["id", "customer", "paid"]
    filter_horizontal = ()
    list_filter = ["customer"]
    fieldsets = ()


admin.site.register(Payment, PaymentAdmin)
