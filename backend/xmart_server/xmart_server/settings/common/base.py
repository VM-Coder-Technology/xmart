"""This module provides base settings."""
import os
from pathlib import Path

import environ

from .utils import get_installed_apps, get_middleware

env = environ.Env()
ENV_FILE_PATH = os.path.join(Path(__file__).resolve().parent.parent.parent, ".env")
env_file = Path(ENV_FILE_PATH)

if env_file.is_file():
    environ.Env.read_env(ENV_FILE_PATH)

# Build paths inside the project like this: BASE_DIR / 'subdir'.
BASE_DIR = Path(__file__).resolve().parent.parent.parent.parent

# SECURITY WARNING: keep the secret key used in production secret!
SECRET_KEY = env("SECRET_KEY")
DEBUG = env("DEBUG", default=False)
# SECURITY WARNING: don't run with debug turned on in production!

EXPOSE_ADMIN_SITE = env("EXPOSE_ADMIN_SITE", default=False)

INSTALLED_APPS = get_installed_apps(DEBUG)

MIDDLEWARE = get_middleware(DEBUG)

ROOT_URLCONF = "xmart_server.urls"

TEMPLATES = [
    {
        "BACKEND": "django.template.backends.django.DjangoTemplates",
        "DIRS": [os.path.join(BASE_DIR, "templates")],
        "APP_DIRS": True,
        "OPTIONS": {
            "context_processors": [
                "django.template.context_processors.debug",
                "django.template.context_processors.request",
                "django.contrib.auth.context_processors.auth",
                "django.contrib.messages.context_processors.messages",
            ],
        },
    },
]

WSGI_APPLICATION = "xmart_server.wsgi.application"

# DATABASES = {
#     "default": {
#         "ENGINE": "django.db.backends.postgresql",
#         "NAME": env("POSTGRES_NAME"),
#         "USER": env("POSTGRES_USER_NAME"),
#         "PASSWORD": env("POSTGRES_PASSWORD"),
#         "HOST": env("POSTGRES_HOST"),
#         "PORT": int(env("POSTGRES_PORT")),
#     }
# }
DATABASES = {
    "default": {
        "ENGINE": "django.db.backends.mysql",
        "NAME": env("MYSQL_NAME"),
        "USER": env("MYSQL_USER_NAME"),
        "PASSWORD": env("MYSQL_PASSWORD"),
        "HOST": env("MYSQL_HOST"),
        "PORT": int(env("MYSQL_PORT")),
    }
}
# Internationalization
# https://docs.djangoproject.com/en/4.1/topics/i18n/

LANGUAGE_CODE = "en-us"

# TIME_ZONE = "UTC"
TIME_ZONE = "Asia/Kolkata"

USE_I18N = True

USE_TZ = True

STATIC_URL = "/static/"
MEDIA_URL = "/media/"
MEDIA_ROOT = os.path.join(BASE_DIR, "media")
STATIC_ROOT = os.path.join(f"{BASE_DIR}", "static")
BUILD_SHA = os.environ.get("BUILD_SHA", default="NOT_FOUND")
SITE_DOMAIN = os.environ.get("SITE_DOMAIN", default=None)

# Default primary key field type
# https://docs.djangoproject.com/en/4.1/ref/settings/#default-auto-field

DEFAULT_AUTO_FIELD = "django.db.models.BigAutoField"
