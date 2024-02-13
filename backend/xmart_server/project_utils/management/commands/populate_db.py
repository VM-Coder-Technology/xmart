"""This module create dummy dataset all at once."""
from typing import Any

from django.core.management import call_command
from django.core.management.base import BaseCommand, CommandError


class Command(BaseCommand):
    """Handle command for creating dummy datasets."""

    help = "Creates dummy data for all models."

    def handle(self, *args: Any, **options: Any) -> None:
        """Handle command operation."""
        try:
            self.stdout.write(self.style.SUCCESS("____Updating tables____"))
            call_command("migrate")
            self.stdout.write(self.style.SUCCESS("____Creating users____"))
            call_command("create_users")
            self.stdout.write(self.style.SUCCESS("____Creating product category____"))
            call_command("create_product_category")
            self.stdout.write(
                self.style.SUCCESS("____Creating sub product category____")
            )
            call_command("create_product_sub_category")
            self.stdout.write(self.style.SUCCESS("____Creating product____"))
            call_command("create_products")
        except Exception as e:
            raise CommandError(f"An error occurred: {str(e)}")
