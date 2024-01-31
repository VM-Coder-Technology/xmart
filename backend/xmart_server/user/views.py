"""This module provides for user."""
from typing import Any

from django.http import HttpRequest
from django.shortcuts import render
from django.utils import timezone
from django.views import View
from django.views.decorators.csrf import csrf_exempt
from rest_framework import generics, status
from rest_framework.response import Response
from rest_framework_simplejwt.views import TokenObtainPairView
from user.serializers import (
    RegisterUserSerializer,
    ResendActivationEmailSerializer,
    UserLoginSerializer,
)
from xmart_server.settings.common import SITE_DOMAIN

from .models import Email_verification, User


class RegisterView(generics.GenericAPIView):
    """Define user registration flow."""

    serializer_class = RegisterUserSerializer

    def post(self, request: HttpRequest, *args: Any, **kwargs: Any) -> Response:
        """Process user registration and validations."""
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save(send_email=True)
        return Response(
            {
                "detail": "Registration successful. Please check your email to verify your account."
            },
            status=status.HTTP_201_CREATED,
        )


class LoginView(TokenObtainPairView):
    """Logic process for user."""

    serializer_class = UserLoginSerializer

    @csrf_exempt
    def post(self, request: HttpRequest) -> Response:
        """Get user data and perform validations."""
        serializer = self.serializer_class(data=request.data)
        if serializer.is_valid(raise_exception=True):
            return Response(serializer.validated_data, status=status.HTTP_200_OK)
        else:
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class VerifyEmailView(View):
    """User email verification process."""

    template_already_verified = "email/already_verified.html"
    template_verification_failed = "email/email_verification_failed.html"
    template_email_verified = "email/email_verified.html"
    template_user_not_exists = "email/user_not_exists.html"

    def get(self, request: HttpRequest, token: str) -> str:
        """Verify email."""
        try:
            verification_record = Email_verification.objects.get(token=token)
            if verification_record.verified:
                return render(
                    request,
                    self.template_already_verified,
                    status=status.HTTP_208_ALREADY_REPORTED,
                )
            if verification_record.expiration_time < timezone.now():
                context = {
                    "user_email": verification_record.user.email,
                    "SITE_DOMAIN": SITE_DOMAIN,
                }
                return render(
                    request,
                    self.template_verification_failed,
                    context=context,
                    status=status.HTTP_400_BAD_REQUEST,
                )

            verification_record.user.account_verified = True
            verification_record.user.save()
            verification_record.verified = True
            verification_record.save()
            return render(
                request, self.template_email_verified, status=status.HTTP_200_OK
            )
        except Email_verification.DoesNotExist:
            context = {
                "user_email": verification_record.user.email,
                "SITE_DOMAIN": SITE_DOMAIN,
            }
            return render(
                request,
                self.template_user_not_exists,
                context=context,
                status=status.HTTP_404_NOT_FOUND,
            )


class ResendEmailVerificationView(generics.GenericAPIView):
    """Provides resend email verification process."""

    serializer_class = ResendActivationEmailSerializer

    def post(self, request: HttpRequest, *args: Any, **kwargs: Any) -> Response:
        """Resend Email verification process."""
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        email = serializer.validated_data["email"]
        try:
            user = User.objects.get(email=email)
            Email_verification.resend_email_verification(user)
            return Response(
                {"detail": "Activation email resent successfully."},
                status=status.HTTP_200_OK,
            )
        except User.DoesNotExist:
            return Response(
                {"detail": "User with this email does not exist."},
                status=status.HTTP_400_BAD_REQUEST,
            )
