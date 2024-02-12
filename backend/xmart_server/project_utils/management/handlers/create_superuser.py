"""THis module create superuser for dummy data."""
from user.models import User


class SuperuserManager:
    """Manage superuser creation."""

    @staticmethod
    def get_or_create_superuser() -> int:
        """Get or create a superuser and return its ID."""
        superuser = User.objects.filter(is_superuser=True).first()
        if not superuser:
            # Create a new superuser with test email and password
            superuser = User.objects.create_user(
                "xmart", "superuser@xmart.com", "xmart_super_user"
            )
            superuser.is_superuser = True
            superuser.is_staff = True
            superuser.save()
            print("Xmart superuser created successfully.")
        return superuser.id
