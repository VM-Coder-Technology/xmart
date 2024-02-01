"""Define permissions set for seller."""
from django.http import HttpRequest
from rest_framework import permissions
from user.enums.role_enum import RoleEnum


class IsSeller(permissions.BasePermission):
    """Custom permission to only allow sellers to edit their own profile."""

    def has_object_permission(
        self, request: HttpRequest, view: None, obj: None
    ) -> bool:
        """Define seller object permission."""
        if request.user.role == RoleEnum.SELLER:
            return True
        else:
            return False
