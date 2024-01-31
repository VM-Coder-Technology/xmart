"""This module provides registration for user."""
from typing import Any

from django.views import View
from django.http import HttpRequest
from rest_framework import generics, status
from rest_framework.response import Response
from user.serializers import (
    RegisterUserSerializer
)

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
