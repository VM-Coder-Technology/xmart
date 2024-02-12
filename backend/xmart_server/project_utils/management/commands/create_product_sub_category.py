"""This module create test products sub category in database."""
import json
import sys
from typing import Any

from django.core.management.base import BaseCommand
from seller.models import ProductCategory, ProductSubCategory

from .create_superuser import SuperuserManager


class Command(BaseCommand):
    """Handle command for creating product subcategories."""

    help = "Create product subcategories from a JSON file."

    def handle(self, *args: Any, **options: Any) -> None:
        """Handle creation of product subcategories."""
        json_file_path = "files/product_sub_categories.json"
        categories_data = self.load_json_data(json_file_path)
        superuser_id = SuperuserManager.get_or_create_superuser()
        for subcategory_data in categories_data:
            self.create_subcategory(subcategory_data, superuser_id)

    def load_json_data(self, json_file_path: str) -> Any:
        """Load data from the JSON file."""
        with open(json_file_path) as json_file:
            return json.load(json_file)

    def create_subcategory(self, subcategory_data: dict, superuser_id: int) -> None:
        """Create a product subcategory from the given data."""
        product_category_name = self.extract_product_category_name(subcategory_data)
        product_category = self.get_or_create_product_category(product_category_name)
        name = subcategory_data.get("name")
        description = subcategory_data.get("description", "")
        image = subcategory_data.get("image")
        self.save_product_subcategory(
            product_category, name, description, image, superuser_id
        )

    def extract_product_category_name(self, subcategory_data: dict) -> str:
        """Extract the product category name from the subcategory data."""
        return subcategory_data.get("product_category", "")

    def get_or_create_product_category(
        self, product_category_name: str
    ) -> ProductCategory:
        """Get or create the product category."""
        try:
            return ProductCategory.objects.get(name=product_category_name)
        except ProductCategory.DoesNotExist:
            error_message = (
                f"Product category '{product_category_name}' does not exist. "
                "Please run the command 'python manage.py create_product_category' to create it."
            )
            self.stdout.write(self.style.WARNING(error_message))
            sys.exit(error_message)

    def save_product_subcategory(
        self,
        product_category: ProductCategory,
        name: str,
        description: str,
        image: str,
        superuser_id: int,
    ) -> None:
        """Save the product subcategory."""
        if not ProductSubCategory.objects.filter(name=name).exists():
            ProductSubCategory.objects.create(
                product_category=product_category,
                name=name,
                description=description,
                image=image,
                superuser_id=superuser_id,
            )
            self.stdout.write(
                self.style.SUCCESS(f"Product subcategory {name} created successfully")
            )
        else:
            self.stdout.write(
                self.style.SUCCESS(f"Product subcategory {name} already exists")
            )
