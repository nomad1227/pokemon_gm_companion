import os
from pathlib import Path
import subprocess
import sys
import tempfile
from unittest import mock

from django.conf import settings
from django.core.management import call_command
from django.core.management.base import CommandError
from django.db import connection
from django.test import SimpleTestCase, TestCase


class FoundationTests(SimpleTestCase):
    def test_home_page_and_local_stylesheet(self):
        response = self.client.get("/", HTTP_HOST="localhost")
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "local development foundation is running")
        self.assertContains(response, "/static/css/site.css")

    def test_unlisted_host_is_rejected(self):
        self.assertEqual(self.client.get("/", HTTP_HOST="example.com").status_code, 400)

    def test_nonlocal_server_address_is_rejected(self):
        for address in ("0.0.0.0:8000", "192.168.1.5:8000", "[::]:8000"):
            with self.subTest(address=address), self.assertRaises(CommandError):
                call_command("runserver", address, use_reloader=False)

    def test_local_server_address_is_allowed(self):
        with mock.patch("django.core.management.commands.runserver.Command.handle", return_value=None) as handle:
            call_command("runserver", "127.0.0.1:8000", use_reloader=False)
            handle.assert_called_once()

    def test_non_development_environment_fails_closed(self):
        env = os.environ.copy()
        env["POKEMON_ENV"] = "live"
        result = subprocess.run(
            [sys.executable, "manage.py", "check"], cwd=settings.BASE_DIR,
            env=env, capture_output=True, text=True, check=False,
        )
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("Only the isolated development environment", result.stderr)

    def test_alternative_settings_are_rejected(self):
        env = os.environ.copy()
        env["DJANGO_SETTINGS_MODULE"] = "other.settings"
        result = subprocess.run(
            [sys.executable, "manage.py", "test"], cwd=settings.BASE_DIR,
            env=env, capture_output=True, text=True, check=False,
        )
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("Only the isolated development settings", result.stderr)

    def test_data_paths_are_fixed_and_separate(self):
        self.assertEqual(settings.MEDIA_ROOT, settings.BASE_DIR / ".local/development/media")
        self.assertEqual(settings.DATABASE_PATH, settings.BASE_DIR / ".local/development/development.sqlite3")

    def test_symlinked_data_directory_is_rejected(self):
        # Copy only settings into a disposable project; never touch local data.
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            (root / "companion").mkdir()
            (root / "companion/settings.py").write_text(
                (settings.BASE_DIR / "companion/settings.py").read_text()
            )
            (root / "outside").mkdir()
            (root / ".local").symlink_to(root / "outside", target_is_directory=True)
            result = subprocess.run(
                [sys.executable, str(root / "companion/settings.py")],
                capture_output=True, text=True, check=False,
            )
            self.assertNotEqual(result.returncode, 0)
            self.assertIn("must not use symlinks", result.stderr)


class DatabaseIsolationTests(TestCase):
    def test_test_database_is_in_memory(self):
        self.assertIn("mode=memory", connection.settings_dict["NAME"])
