"""This module provides login for user."""

from django.http import HttpRequest
from rest_framework_simplejwt.views import TokenObtainPairView
from django.views.decorators.csrf import csrf_exempt
from rest_framework.response import Response
from rest_framework import status
from user.serializers import (
    UserLoginSerializer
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

