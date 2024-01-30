"""This module represents migrations for user model."""
import uuid

import django.db.models.deletion
from django.conf import settings
from django.db import migrations, models


class Migration(migrations.Migration):
    """Create migrations for user."""

    dependencies = [
        ("user", "0002_alter_user_phone_number"),
    ]

    operations = [
        migrations.CreateModel(
            name="Email_verification",
            fields=[
                (
                    "id",
                    models.BigAutoField(
                        auto_created=True,
                        primary_key=True,
                        serialize=False,
                        verbose_name="ID",
                    ),
                ),
                (
                    "token",
                    models.UUIDField(
                        default=uuid.uuid4,
                        editable=False,
                        help_text="Unique token",
                        unique=True,
                    ),
                ),
                (
                    "verified",
                    models.BooleanField(default=False, help_text="Verification field"),
                ),
                (
                    "expiration_time",
                    models.DateTimeField(
                        blank=True,
                        help_text="Expiration time for the verification link",
                        null=True,
                    ),
                ),
                (
                    "user",
                    models.ForeignKey(
                        help_text="Attach user model",
                        on_delete=django.db.models.deletion.CASCADE,
                        to=settings.AUTH_USER_MODEL,
                    ),
                ),
            ],
        ),
    ]
