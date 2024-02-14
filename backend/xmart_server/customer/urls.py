"""This define urls for customer profile."""
from django.urls import include, path
from rest_framework.routers import DefaultRouter

from .views import (
    AddToCartViewSet,
    CustomerAddressViewSet,
    CustomerProfileView,
    PaymentViewSet,
)

router = DefaultRouter()
router.register(r"customer", CustomerProfileView, basename="customer-api")
router.register(r"customer-location", CustomerAddressViewSet, "customer-address-api")
router.register(r"cart", AddToCartViewSet, basename="cart-api")
router.register(r"payment", PaymentViewSet, basename="payment")
urlpatterns = [
    path("", include(router.urls)),
]
