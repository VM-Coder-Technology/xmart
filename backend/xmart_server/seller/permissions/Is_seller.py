"""Define permissions set for seller."""
from django.http import HttpRequest
from rest_framework import permissions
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
        if request.method in ["PUT", "PATCH", "DELETE"]:
            # Allow PUT and PATCH only if the user is the seller of the object
            return obj.seller == request.user
        else:
            # For other methods, use the existing logic
            return self.has_permission(request, view)

    def has_permission(self, request: HttpRequest, view: None) -> bool:
        """Check if the user associated with the request is a seller."""
        # """Define seller permission for different HTTP methods."""
        if request.method in self.SAFE_METHODS:
            # Allow GET and LIST for all users
            return True
        elif (
            request.method in self.UNSAFE_METHODS
            and request.user.role == RoleEnum.SELLER.value
        ):
            print(request.user)
            # Allow POST, PUT/PATCH, DELETE for sellers
            return True
        else:
            # Deny other methods for non-sellers
            return False
