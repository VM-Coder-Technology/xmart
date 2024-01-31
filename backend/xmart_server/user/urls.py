"""This module provides urls to views."""
from django.urls import path

from .views.login_view import LoginView
from .views.register_view import RegisterView
from .views.resend_email_view import ResendEmailVerificationView
from .views.verify_email_view import VerifyEmailView

urlpatterns = [
    path("register/", RegisterView.as_view()),
    path("login/", LoginView.as_view(), name="token_obtain_pair"),
    path("verify/<token>/", VerifyEmailView.as_view(), name="verify_email"),
    path("resend-email/", ResendEmailVerificationView.as_view(), name="resend_email"),
]
