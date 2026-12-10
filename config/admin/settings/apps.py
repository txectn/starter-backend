
from ..admin.UNFOLD import UNFOLD

# Installed apps
INSTALLED_APPS = [
    "unfold",

    # Django apps
    "django.contrib.admin",
    "django.contrib.auth",
    "django.contrib.contenttypes",
    "django.contrib.sessions",
    "django.contrib.messages",
    "django.contrib.staticfiles",

    # Third-party apps
    "rest_framework",
    "corsheaders",
    "django_cleanup.apps.CleanupConfig",
    "django_filters",
]

# Unfold admin configuration
UNFOLD = UNFOLD
