"""This module create test users in database."""
import json
from typing import Any

from django.core.management.base import BaseCommand
from user.models import User


class Command(BaseCommand):
    """Handle command for create and check users."""

    help = "Check and create users from a JSON file"

    def handle(self, *args: Any, **options: Any) -> None:
        """Create user in database."""
        json_file_path = "files/users.json"

        with open(json_file_path) as json_file:
            users_data = json.load(json_file)

            for user_data in users_data:
                username = user_data.get("username")
                email = user_data.get("email")
                role = user_data.get("role")
                password = user_data.get("password")
                first_name = user_data.get("first_name")
                last_name = user_data.get("last_name")
                # country_code = user_data.get("country_code")
                phone_number = user_data.get("phone_number")

                # Check if the user already exists
                if not User.objects.filter(username=username, email=email).exists():
                    # Create the user if it doesn't exist
                    User.objects.create_user(
                        username=username,
                        email=email,
                        role=role,
                        first_name=first_name,
                        last_name=last_name,
                        password=password,
                        # country_code=country_code,
                        phone_number=phone_number,
                        email_verified=True,
                    )
                    self.stdout.write(
                        self.style.SUCCESS(f"User {username} created successfully")
                    )
                else:
                    self.stdout.write(
                        self.style.SUCCESS(f"User {username} already exists")
                    )
