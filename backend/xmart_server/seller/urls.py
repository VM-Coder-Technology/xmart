"""This define urls for seller profile."""
from django.urls import include, path
from rest_framework.routers import DefaultRouter

<<<<<<< Updated upstream
from .views import ProductCategoryViewset, ProductViewsets, SellerProfileView

=======
from .views.product_category_views import ProductCategoryViewSet
from .views.product_sub_category_views import ProductSubCategoryViewSet
from .views.product_views import ProductViewsets
from .views.seller_profile_view import SellerProfileView

>>>>>>> Stashed changes

router = DefaultRouter()
router.register(r"products", ProductViewsets, basename="product-api")
router.register(
<<<<<<< Updated upstream
    r"product_category", ProductCategoryViewset, basename="product-category-api"
)
=======
    r"product-categories", ProductCategoryViewSet, basename="product-category-api"
)
router.register(
    r"product-subcategories",
    ProductSubCategoryViewSet,
    basename="product-subcategories-api",
)

>>>>>>> Stashed changes
urlpatterns = [
    path("profile/", SellerProfileView.as_view()),
    path("", include(router.urls)),
]
