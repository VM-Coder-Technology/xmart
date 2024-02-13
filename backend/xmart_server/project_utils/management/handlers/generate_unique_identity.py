"""This module will generate unique custom uuid."""
import random
import string
import uuid


class CustomUUIDGenerator:
    """Generate custom unique uuid for name and email generations."""

    def __init__(self, num_digits: int = 4, num_letters: int = 4) -> None:
        """Initialize the variables."""
        self.num_digits = num_digits
        self.num_letters = num_letters

    def generate_custom_uuid(self) -> uuid:
        """Generate custom uuid."""
        digits = "".join(random.choices(string.digits, k=self.num_digits))
        letters = "".join(random.choices(string.ascii_letters, k=self.num_letters))
        custom_uuid = digits + letters
        return custom_uuid
