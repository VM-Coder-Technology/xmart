"""This define urls for seller profile."""
from django.urls import include, path
from rest_framework.routers import DefaultRouter

from .views import (
    ProductCategoryViewSet,
    ProductSubCategoryViewSet,
    ProductViewsets,
    SellerProfileView,
)

router = DefaultRouter()
router.register(r"products", ProductViewsets, basename="product-api")
router.register(
    r"product_category", ProductCategoryViewSet, basename="product-category-api"
)
router.register(
    r"product_sub_category",
    ProductSubCategoryViewSet,
    basename="product-sub-category-api",
)

urlpatterns = [
    path("profile/", SellerProfileView.as_view()),
    path("", include(router.urls)),
]
