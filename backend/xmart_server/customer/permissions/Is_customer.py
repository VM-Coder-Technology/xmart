"""Define permissions set for customer."""

from typing import Any

from django.http import HttpRequest
from rest_framework import permissions


class IsCustomer(permissions.BasePermission):
    """Custom permission to only allow customers to edit their own profiles."""

    SAFE_METHODS = ["GET", "HEAD", "OPTIONS"]

    def has_permission(self, request: HttpRequest, view: None) -> None:
        """Check if the user associated with the request is the owner of the customer profile."""
        if request.method in self.SAFE_METHODS:
            return True
        elif request.method in ["PUT", "PATCH"]:
            return True  # Allow PUT and PATCH requests
        return False

    def has_object_permission(self, request: HttpRequest, view: None, obj: Any) -> bool:
        """Modify custom object permission."""
        return obj.customer.user == request.user
