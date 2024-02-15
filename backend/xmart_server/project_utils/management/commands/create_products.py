"""This module create test products in database."""
import json
import os
import sys
from typing import Any

from django.core.files.base import ContentFile
from django.core.management.base import BaseCommand
from project_utils.management import ImageDownloader
from project_utils.management.handlers import SellerManager
from seller.models import Product, ProductSubCategory


class Command(BaseCommand):
    """Handle command for creating products."""

    help = "Check and create products from a JSON file"

    def load_json_data(self, json_file_path: str) -> str:
        """Load data from the JSON file."""
        with open(json_file_path) as json_file:
            return json.load(json_file)

    def handle(self, *args: Any, **options: Any) -> None:
        """Create products from a JSON file."""
        json_file_path = "files/products.json"
        products_data = self.load_json_data(json_file_path)
        seller_manager = SellerManager()
        seller_id = seller_manager.get_or_create_seller()
        for product_data in products_data:
            self.create_product(product_data, seller_id)

    def get_or_create_product_category(
        self, product_sub_category_name: str
    ) -> ProductSubCategory:
        """Get or create the product sub category."""
        try:
            product_sub_category_name = product_sub_category_name + " Test"
            return ProductSubCategory.objects.get(name=product_sub_category_name)
        except ProductSubCategory.DoesNotExist:
            error_message = (
                f"Product sub category '{product_sub_category_name}' does not exist. "
                "Please run the command 'python manage.py create_product_sub_category' to create it."
            )
            self.stdout.write(self.style.WARNING(error_message))
            sys.exit(error_message)

    def extract_product_category_name(self, product_data: dict) -> str:
        """Extract the product category name from the product data."""
        return product_data.get("product_sub_category", "")

    def save_product(
        self,
        product_sub_category: ProductSubCategory,
        name: str,
        description: str,
        image_path: str,
        seller_id: int,
        price: int,
        stock: int,
    ) -> None:
        """Save the product subcategory."""
        if not Product.objects.filter(name=name).exists():
            product = Product.objects.create(
                product_sub_category=product_sub_category,
                name=name,
                description=description,
                seller_id=seller_id,
                stock=stock,
                price=price,
            )
            if image_path:
                self.add_product_image(product, image_path)
            self.stdout.write(
                self.style.SUCCESS(f"Product {name} created successfully")
            )
        else:
            self.stdout.write(self.style.SUCCESS(f"Product {name} already exists"))

    def add_product_image(self, product: Product, image_path: str) -> None:
        """Add category image to product category."""
        image_name = os.path.basename(image_path)
        product.image.save(
            image_name,
            ContentFile(open(image_path, "rb").read()),
        )
        product.save()
        os.remove(image_path)

    def create_product(self, product_data: dict, seller_id: int) -> None:
        """Create product from json file."""
        product_sub_category_name = self.extract_product_category_name(product_data)
        product_sub_category = self.get_or_create_product_category(
            product_sub_category_name
        )
        name = product_data.get("name") + " Test"
        description = product_data.get("description", "")
        price = product_data.get("price", 100)
        stock = product_data.get("stock", 10)
        image_url = product_data.get("image")
        image_name = os.path.basename(image_url)
        image_path = ImageDownloader.download_image(
            self, f"media/product/products/{image_name}", image_url
        )
        self.save_product(
            product_sub_category,
            name,
            description,
            image_path,
            seller_id,
            price,
            stock,
        )
