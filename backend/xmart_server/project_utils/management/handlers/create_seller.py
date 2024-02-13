"""This module create seller for dummy data."""
from seller.models import SellerProfile
from user.enums.role_enum import RoleEnum
from user.models import User

from .generate_unique_identity import CustomUUIDGenerator


class SellerManager:
    """Manage seller creation."""

    def get_or_create_seller(self) -> int:
        """Get or create a seller and return its ID."""
        seller = SellerProfile.objects.filter(
            account_authorized=True,
            user__email__icontains="test",
            user__username__icontains="test",
        ).first()
        if not seller:
            user = self.create_seller_user()
            seller = self.create_seller_profile(user)
        return seller.id

    def create_seller_user(self) -> User:
        """Create test seller user."""
        unique_identity = CustomUUIDGenerator()
        random_name = unique_identity.generate_custom_uuid()
        user = User.objects.create_user(
            random_name + "_test_seller",
            f"{random_name}_testseller@xmart.com",
            "xmart_test_seller",
        )
        user.email_verified = True
        user.role = RoleEnum.SELLER.value
        user.save()
        print("Xmart test seller created successfully.")
        return user

    def create_seller_profile(self, user: User) -> int:
        """Create seller profile from seller user id."""
        seller = SellerProfile.objects.create(user=user, account_authorized=True)
        print("Xmart test seller profile created successfully.")
        return seller
