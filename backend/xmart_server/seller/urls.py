"""This define urls for seller profile."""
from django.urls import include, path
from rest_framework.routers import DefaultRouter

from .views.product_views import ProductViewsets
from .views.seller_profile_view import SellerProfileView

router = DefaultRouter()
router.register(r"products", ProductViewsets, basename="product-api")
urlpatterns = [
    path("profile/", SellerProfileView.as_view()),
    path("", include(router.urls)),
]
