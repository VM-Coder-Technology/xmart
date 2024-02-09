"""This module create test products in database."""

import json
from typing import Any

from django.core.management.base import BaseCommand
from seller.models import Product


class Command(BaseCommand):
    """Handle command for creating products."""

    help = "Check and create products from a JSON file"

    def handle(self, *args: Any, **options: Any) -> None:
        """Create products from a JSON file."""
        json_file_path = "files/products.json"

        with open(json_file_path) as json_file:
            products_data = json.load(json_file)

            for product_data in products_data:
                name = product_data.get("name")
                price = product_data.get("price")

                if not Product.objects.filter(name=name).exists():
                    Product.objects.create(
                        name=name,
                        price=price,
                    )
                    self.stdout.write(
                        self.style.SUCCESS(f"Product {name} created successfully")
                    )
                else:
                    self.stdout.write(
                        self.style.SUCCESS(f"Product {name} already exists")
                    )
