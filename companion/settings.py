"""Local development settings; live operation is deliberately unsupported."""
import os
from pathlib import Path

from django.core.exceptions import ImproperlyConfigured

BASE_DIR = Path(__file__).resolve().parent.parent

# Never accept a path from the environment. Reject aliases and symlinks so the
# fixed development directory cannot resolve to a live data location.
DATA_DIR = BASE_DIR / ".local" / "development"
DATABASE_PATH = DATA_DIR / "development.sqlite3"
MEDIA_PATH = DATA_DIR / "media"
for path in (DATA_DIR, DATABASE_PATH, MEDIA_PATH):
    if path.resolve() != path:
        raise ImproperlyConfigured("Development data paths must not use symlinks.")
if DATABASE_PATH.exists() and DATABASE_PATH.stat().st_nlink != 1:
    raise ImproperlyConfigured("The development database must not have multiple hard links.")
if os.environ.get("POKEMON_ENV", "development") != "development":
    raise ImproperlyConfigured("Only the isolated development environment is supported.")

SECRET_KEY = "local-development-only-not-for-real-accounts"
DEBUG = True
ALLOWED_HOSTS = ["localhost", "127.0.0.1", "[::1]"]

INSTALLED_APPS = ["core", "django.contrib.staticfiles"]
MIDDLEWARE = [
    "django.middleware.security.SecurityMiddleware",
    "django.middleware.common.CommonMiddleware",
    "django.middleware.csrf.CsrfViewMiddleware",
]
ROOT_URLCONF = "companion.urls"
TEMPLATES = [{
    "BACKEND": "django.template.backends.django.DjangoTemplates",
    "DIRS": [BASE_DIR / "templates"],
    "APP_DIRS": True,
    "OPTIONS": {},
}]
WSGI_APPLICATION = "companion.wsgi.application"
DATABASES = {
    "default": {
        "ENGINE": "django.db.backends.sqlite3",
        "NAME": DATABASE_PATH,
        "TEST": {"NAME": ":memory:"},
    }
}
STATIC_URL = "static/"
STATICFILES_DIRS = [BASE_DIR / "static"]
MEDIA_ROOT = MEDIA_PATH
DEFAULT_AUTO_FIELD = "django.db.models.BigAutoField"
