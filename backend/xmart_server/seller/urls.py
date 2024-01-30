"""This define urls for seller profile."""
from django.urls import include, path
from rest_framework.routers import DefaultRouter

from .views import SellerProfile

router = DefaultRouter()
router.register(r"profile", SellerProfile, basename="seller-profile")

urlpatterns = [
    path("", include(router.urls)),
]
