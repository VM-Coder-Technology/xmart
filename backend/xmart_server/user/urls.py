"""This module provides urls to views."""
from django.urls import path

from .views import LoginView, RegisterView, ResendEmailVerificationView, VerifyEmailView

urlpatterns = [
    path("register/", RegisterView.as_view()),
    path("login/", LoginView.as_view(), name="token_obtain_pair"),
    path("verify/<token>/", VerifyEmailView.as_view(), name="verify_email"),
    path("resend-email/", ResendEmailVerificationView.as_view(), name="resend_email"),
]
