"""This define urls for seller profile."""
from django.urls import include, path
from rest_framework.routers import DefaultRouter

from .views import ProductCategoryViewset, ProductViewsets, SellerProfileView

router = DefaultRouter()
router.register(r"products", ProductViewsets, basename="product-api")
router.register(
    r"product_category", ProductCategoryViewset, basename="product-category-api"
)
urlpatterns = [
    path("profile/", SellerProfileView.as_view()),
    path("", include(router.urls)),
]
