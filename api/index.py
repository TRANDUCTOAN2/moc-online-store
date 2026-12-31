"""Public, disposable store demo. No external orders or delivery."""

import os
import secrets
import tempfile
from pathlib import Path

os.environ["DJANGO_SETTINGS_MODULE"] = "config.settings"
from django.conf import settings
from django.core.management import call_command
from django.core.wsgi import get_wsgi_application

root = Path(tempfile.mkdtemp(prefix="moc-"))
settings.DEBUG = False
settings.SECRET_KEY = secrets.token_urlsafe(48)
settings.TRACKING_SIGNING_KEY = secrets.token_urlsafe(48)
settings.SECURE_PROXY_SSL_HEADER = ("HTTP_X_FORWARDED_PROTO", "https")
settings.ALLOWED_HOSTS = ["127.0.0.1", "localhost", ".vercel.app", ".tmp.now"]
settings.DATABASES = {
    "default": {
        "ENGINE": "django.db.backends.sqlite3",
        "NAME": root / "demo.sqlite3",
        "OPTIONS": {"transaction_mode": "IMMEDIATE"},
    }
}
settings.MEDIA_ROOT = root / "media"
settings.ROOT_URLCONF = "config.demo_urls"
settings.TEMPLATES[0]["OPTIONS"]["context_processors"].append("config.demo_urls.banner")
app = get_wsgi_application()
call_command("migrate", interactive=False, verbosity=0)
call_command("seed_demo", verbosity=0)
