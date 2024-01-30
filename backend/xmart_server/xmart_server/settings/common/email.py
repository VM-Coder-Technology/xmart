"""This module provides email settings for xmart server."""
from __future__ import annotations

from .base import DEBUG, env
from .utils import get_email_backend

EMAIL_BACKEND = get_email_backend(DEBUG)
# Optional SMTP authentication information for EMAIL_HOST.
EMAIL_HOST_USER = env("EMAIL_HOST_USER")
EMAIL_HOST_PASSWORD = env("EMAIL_HOST_PASSWORD")
EMAIL_USE_TLS = True
# Host for sending e-mail.
EMAIL_HOST = "smtp.gmail.com"

# Port for sending e-mail.
EMAIL_PORT = 587
