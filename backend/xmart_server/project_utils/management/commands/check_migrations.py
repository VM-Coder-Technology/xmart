"""This Module will provide automatic inspection on Migration files."""
import pkgutil
from argparse import ArgumentParser
from importlib import import_module

from django.core.management.base import BaseCommand
from django.db.migrations import AlterField, DeleteModel, RemoveField
from django.db.migrations.loader import MigrationLoader
from xmart_server.settings.common import get_installed_apps


class Command(BaseCommand):
    """Define check migration utility."""

    help = "Check migrations for specific operations in an app"

    EXCLUDED_MIGRATIONS = [
        "0004_alter_product_seller",
        "0002_remove_sellerprofile_account_authorized",
        "0007_alter_sellerprofile_user",
        "0006_alter_product_image",
        "0002_customeraddress_district_alter_customeraddress_user",
        "0004_alter_customerprofile_user",
    ]

    def add_arguments(self, parser: ArgumentParser) -> None:
        """Customize command arguments."""
        parser.add_argument(
            "app_name", nargs="?", type=str, help="Name of a Django app"
        )
        parser.add_argument(
            "--throw-exception", action="store_true", help="Throw exception"
        )

    def handle(self, *args: tuple, **kwargs: dict) -> None:
        """Perform command handler function."""
        app_name = kwargs["app_name"]
        throw_exception = kwargs.get("throw_exception", False)
        risky_migrations = []

        app_list = self.get_app_list(app_name)
        for app in app_list:
            self.process_migrations(app, risky_migrations, throw_exception)

        if risky_migrations and throw_exception:
            self.raise_exception(risky_migrations)

    def get_app_list(self, app_name: str) -> list:
        """Get app name from command arguments."""
        if app_name:
            return [app_name]
        installed_apps = get_installed_apps(debug=False)
        xmart_apps = installed_apps[6:10]
        return xmart_apps

    def process_migrations(
        self, app: str, risky_migrations: list, throw_exception: bool
    ) -> None:
        """Process each migrations."""
        module_name, _ = MigrationLoader.migrations_module(app)
        module = import_module(module_name)
        migrations_list = self.get_migrations_list(module)

        for migration in migrations_list:
            self.check_migration(migration, module_name, risky_migrations)

    def get_migrations_list(self, module: str) -> set:
        """Get list of all migrations."""
        return {
            name
            for _, name, is_pkg in pkgutil.iter_modules(module.__path__)
            if not is_pkg and name[0] not in "-~"
        }

    def check_migration(
        self, migration: str, module_name: str, risky_migrations: list
    ) -> None:
        """Perform migrations inspections."""
        if migration in self.EXCLUDED_MIGRATIONS:
            print(f"Skipping migration: {migration}")
            return
        print(f"Checking {migration}")
        migration_path = f"{module_name}.{migration}"

        try:
            migration_module = import_module(migration_path)
        except ImportError:
            print(f"Could not import Migrations {migration}")
            return

        class_name = getattr(migration_module, "Migration")
        if class_name:
            self.check_operations(class_name, migration, risky_migrations)

    def check_operations(
        self, class_name: type, migration: str, risky_migrations: list
    ) -> None:
        """Inspect each migration's operations."""
        for operation in class_name.operations:
            if any(
                [
                    isinstance(operation, AlterField),
                    isinstance(operation, RemoveField),
                    isinstance(operation, DeleteModel),
                ]
            ):
                print(f"{migration} has {operation.__class__.__name__} operation")
                risky_migrations.append([migration, operation.__class__.__name__])

    def raise_exception(self, risky_migrations: list) -> None:
        """Raise exception for risky migrations."""
        raise Exception(
            f"Risky operation found in the following migration files: {risky_migrations}"
        )
