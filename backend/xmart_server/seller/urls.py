"""This define urls for seller profile."""
from django.urls import path

# from views.seller_profile_view import SellerProfileView
from .views.seller_profile_view import SellerProfileView

urlpatterns = [
    path("profile/", SellerProfileView.as_view()),
]
