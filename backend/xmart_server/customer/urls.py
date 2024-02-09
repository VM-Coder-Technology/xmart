"""This define urls for customer profile."""
from django.urls import include, path
from rest_framework.routers import DefaultRouter

from .views import AddToCartViewSet, CustomerAddressViewSet, CustomerProfileView

router = DefaultRouter()
router.register(r"customer", CustomerProfileView, basename="customer-api")
router.register(r"customer-location", CustomerAddressViewSet)
router.register(r"add-to-cart", AddToCartViewSet)
urlpatterns = [
    path("", include(router.urls)),
]
