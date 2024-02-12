"""Define permissions set for seller."""
from django.http import HttpRequest
from rest_framework import permissions
from rest_framework.permissions import SAFE_METHODS
from seller.models import Product
from user.enums.role_enum import RoleEnum


class IsSeller(permissions.BasePermission):
    """Custom permission to only allow sellers to edit their own profile."""

    SAFE_METHODS = ["GET"]
    UNSAFE_METHODS = ["PATCH", "PUT", "DELETE"]

    def has_object_permission(
        self, request: HttpRequest, view: None, obj: Product
    ) -> bool:
        """Define object-level permission for PUT and PATCH."""
        if request.method in self.UNSAFE_METHODS:
            # Allow PUT and PATCH only if the user is the seller of the object
            return obj.seller.user == request.user
        else:
            # For other methods, use the existing logic
            return self.has_permission(request, view)

    def has_permission(self, request: HttpRequest, view: None) -> bool:
        """Check if the user associated with the request is a seller and is authorized."""
        if request.method in SAFE_METHODS:
            # Allow GET, HEAD, and OPTIONS requests for all users
            return True
        elif request.user.is_authenticated:
            # Check if the user is authenticated and has the role of a seller
            return request.user.role == RoleEnum.SELLER.value
        else:
            # Deny access if the user is not authenticated
            return False
