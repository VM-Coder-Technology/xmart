from django.core.management.base import BaseCommand, CommandError
from user.models import User
from seller.models import Product, ProductCategory, ProductSubCategory
from customer.models import Cart

class Command(BaseCommand):
    help = 'Removes all test data added by populate_db command.'

    def handle(self, *args, **options):
        try:
            self.stdout.write(self.style.SUCCESS("____Removing test data____"))
            # Delete customer carts
            self.stdout.write(self.style.SUCCESS("____Removing customer carts____"))
            Cart.objects.all().delete()

            self.stdout.write(self.style.SUCCESS("____Removing products____"))
            Product.objects.all().delete()

            self.stdout.write(self.style.SUCCESS("____Removing sub product category____"))
            ProductSubCategory.objects.all().delete()

            self.stdout.write(self.style.SUCCESS("____Removing product category____"))
            ProductCategory.objects.all().delete()

            self.stdout.write(self.style.SUCCESS("____Removing users____"))
            User.objects.all().delete()
        except Exception as e:
            raise CommandError(f"An error occurred: {str(e)}")
