"""This define urls for seller profile."""
from django.urls import path

from .views import SellerProfile

urlpatterns = [
    path("profile/", SellerProfile.as_view()),
]
