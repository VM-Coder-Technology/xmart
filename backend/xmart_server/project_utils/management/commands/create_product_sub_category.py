"""This module create test products sub category in database."""
import json
import os
import sys
from typing import Any

from django.core.files.base import ContentFile
from django.core.management.base import BaseCommand
from project_utils.management import ImageDownloader, SuperuserManager
from seller.models import ProductCategory, ProductSubCategory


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
        name = subcategory_data.get("name") + " Test"
        description = subcategory_data.get("description", "")
        image_url = subcategory_data.get("image")
        image_name = os.path.basename(image_url)
        image_path = ImageDownloader.download_image(
            self, f"media/product/category/{image_name}", image_url
        )
        self.save_product_subcategory(
            product_category, name, description, image_path, superuser_id
        )

    def extract_product_category_name(self, subcategory_data: dict) -> str:
        """Extract the product category name from the subcategory data."""
        return subcategory_data.get("product_category", "")

    def get_or_create_product_category(
        self, product_category_name: str
    ) -> ProductCategory:
        """Get or create the product category."""
        try:
            product_category_name = product_category_name + " Test"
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
        image_path: str,
        superuser_id: int,
    ) -> None:
        """Save the product subcategory."""
        if not ProductSubCategory.objects.filter(name=name).exists():
            sub_category = ProductSubCategory.objects.create(
                product_category=product_category,
                name=name,
                description=description,
                superuser_id=superuser_id,
            )
            if image_path:
                self.add_sub_category_image(sub_category, image_path)
            self.stdout.write(
                self.style.SUCCESS(f"Product category {name} created successfully")
            )
            self.stdout.write(
                self.style.SUCCESS(f"Product subcategory {name} created successfully")
            )
        else:
            self.stdout.write(
                self.style.SUCCESS(f"Product subcategory {name} already exists")
            )

    def add_sub_category_image(
        self, sub_category: ProductSubCategory, image_path: str
    ) -> None:
        """Add category image to product category."""
        image_name = os.path.basename(image_path)
        sub_category.image.save(
            image_name,
            ContentFile(open(image_path, "rb").read()),
        )
        sub_category.save()
        os.remove(image_path)
