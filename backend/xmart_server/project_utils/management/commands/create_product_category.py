"""This module created dummy product categories."""
import json
import os
from typing import Any

from django.core.files.base import ContentFile
from django.core.management.base import BaseCommand
from seller.models import ProductCategory

from .create_superuser import SuperuserManager
from .image_downloader import ImageDownloader


class Command(BaseCommand):
    """Handle command for creating product categories."""

    help = "Check and create product categories from a JSON file"

    def handle(self, *args: Any, **options: Any) -> None:
        """Handle the command."""
        json_file_path = "files/product_categories.json"
        categories_data = self.load_json_data(json_file_path)
        superuser_id = SuperuserManager.get_or_create_superuser()
        self.create_product_categories(categories_data, superuser_id)

    def load_json_data(self, json_file_path: str) -> str:
        """Load data from the JSON file."""
        with open(json_file_path) as json_file:
            return json.load(json_file)

    def create_product_categories(
        self, categories_data: str, superuser_id: int
    ) -> None:
        """Create product categories from the provided data."""
        for category_data in categories_data:
            name = category_data.get("name")
            description = category_data.get("description", "")
            image_url = category_data.get("image")
            image_name = os.path.basename(image_url)
            image_path = ImageDownloader.download_image(
                self, f"media/product/category/{image_name}", image_url
            )
            self.create_category(name, description, image_path, superuser_id)

    def create_category(
        self, name: str, description: str, image_path: str, superuser_id: str
    ) -> None:
        """Create a product category."""
        if not ProductCategory.objects.filter(name=name).exists():
            category = ProductCategory.objects.create(
                name=name,
                description=description,
                superuser_id=superuser_id,
            )
            if image_path:
                self.add_category_image(category, image_path)
            self.stdout.write(
                self.style.SUCCESS(f"Product category {name} created successfully")
            )
        else:
            self.stdout.write(
                self.style.SUCCESS(f"Product category {name} already exists")
            )

    def add_category_image(self, category: ProductCategory, image_path: str) -> None:
        """Add category image to product category."""
        image_name = os.path.basename(image_path)
        category.image.save(
            image_name,
            ContentFile(open(image_path, "rb").read()),
        )
        category.save()
        os.remove(image_path)
