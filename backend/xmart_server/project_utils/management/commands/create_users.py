"""This module creates test users in the database."""
import json
from typing import Any

from django.core.management.base import BaseCommand
from seller.models import SellerProfile
from user.enums.role_enum import RoleEnum
from user.models import User


class Command(BaseCommand):
    """Handle command for creating and checking users."""

    help = "Check and create users from a JSON file"

    def create_user(self, user_data: dict) -> None:
        """Create a user in the database."""
        username = user_data.get("username")
        email = user_data.get("email")
        role = user_data.get("role")
        password = user_data.get("password")
        first_name = user_data.get("first_name")
        last_name = user_data.get("last_name")
        phone_number = user_data.get("phone_number")

        # Check if the user already exists
        if not User.objects.filter(username=username, email=email).exists():
            # Create the user if it doesn't exist
            user = User.objects.create_user(
                username=username,
                email=email,
                role=role,
                first_name=first_name,
                last_name=last_name,
                password=password,
                phone_number=phone_number,
                email_verified=True,
            )
            if role == RoleEnum.SELLER.value:
                seller_profile = SellerProfile.objects.get(user=user)
                seller_profile.account_authorized = True
                seller_profile.save(0)

            self.stdout.write(
                self.style.SUCCESS(f"User {username} created successfully")
            )
        else:
            self.stdout.write(self.style.SUCCESS(f"User {username} already exists"))

    def handle(self, *args: Any, **options: Any) -> None:
        """Handle creating users from a JSON file."""
        json_file_path = "files/users.json"

        with open(json_file_path) as json_file:
            users_data = json.load(json_file)

            for user_data in users_data:
                self.create_user(user_data)
