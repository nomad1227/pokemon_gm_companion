from unittest.mock import patch
from django.contrib.auth import get_user_model
from django.core.management import call_command
from django.core.management.base import CommandError
from django.db import IntegrityError, transaction
from django.db.models.deletion import ProtectedError
from django.test import Client, TestCase
from django.urls import reverse
from trainers.models import Trainer

User = get_user_model()
PASSWORD = "Synthetic-safe-password-492!"


class SecurityTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.gm = User.objects.create_user(username="gmtest", password=PASSWORD, role=User.Role.GM)
        cls.one = User.objects.create_user(username="playerone", password=PASSWORD)
        cls.two = User.objects.create_user(username="playertwo", password=PASSWORD)
        cls.first = Trainer.objects.create(name="First", owner=cls.one)
        cls.second = Trainer.objects.create(name="Second", owner=cls.one)
        cls.private = Trainer.objects.create(name="Private", owner=cls.two)

    def sign_in(self, user, client=None):
        client = client or self.client
        response = client.post(reverse("login"), {"username": user.username, "password": PASSWORD})
        self.assertEqual(response.status_code, 302)
        return client

    def test_login_logout_persistent_and_invalid_password(self):
        self.assertEqual(self.client.post(reverse("login"), {"username": self.one.username, "password": "wrong"}).status_code, 200)
        self.sign_in(self.one)
        self.assertFalse(self.client.session.get_expire_at_browser_close())
        self.assertEqual(self.client.get(reverse("trainer_list")).status_code, 200)
        self.assertEqual(self.client.get(reverse("logout")).status_code, 405)
        self.client.post(reverse("logout"))
        self.assertEqual(self.client.get(reverse("trainer_list")).status_code, 302)

    def test_ownership_multiple_and_no_leak(self):
        self.sign_in(self.one)
        response = self.client.get(reverse("trainer_list"))
        self.assertContains(response, "First")
        self.assertContains(response, "Second")
        self.assertNotContains(response, "Private")
        self.assertEqual(self.client.get(reverse("trainer_detail", args=[self.private.pk])).status_code, 404)

    def test_player_direct_and_forged_requests_denied(self):
        self.sign_in(self.one)
        for url in (reverse("account_list"), reverse("account_create"), reverse("trainer_create"), reverse("trainer_edit", args=[self.first.pk]), reverse("password_reset", args=[self.two.pk])):
            self.assertEqual(self.client.get(url).status_code, 403)
            self.assertEqual(self.client.post(url, {"role": "gm", "is_superuser": "on", "owner": self.two.pk}).status_code, 403)
        for url in (reverse("account_action", args=[self.two.pk, "disable"]), reverse("trainer_archive", args=[self.first.pk])):
            self.assertEqual(self.client.post(url).status_code, 403)
        self.one.refresh_from_db()
        self.first.refresh_from_db()
        self.assertEqual(self.one.role, User.Role.PLAYER)
        self.assertFalse(self.one.is_superuser)
        self.assertFalse(self.first.archived)
        self.assertEqual(self.first.owner, self.one)

    def test_reassign_and_archive_immediately_block_old_owner(self):
        player = self.sign_in(self.one, Client())
        self.sign_in(self.gm)
        self.assertEqual(self.client.post(reverse("trainer_edit", args=[self.first.pk]), {"name": "First", "owner": self.two.pk}).status_code, 302)
        self.assertEqual(player.get(reverse("trainer_detail", args=[self.first.pk])).status_code, 404)
        self.client.post(reverse("trainer_archive", args=[self.second.pk]))
        self.assertEqual(player.get(reverse("trainer_detail", args=[self.second.pk])).status_code, 404)
        self.assertContains(self.client.get(reverse("trainer_detail", args=[self.second.pk])), "archived")
        self.assertTrue(Trainer.objects.filter(pk=self.second.pk).exists())

    def test_gm_create_player_cannot_promote_or_set_flags(self):
        self.sign_in(self.gm)
        response = self.client.post(reverse("account_create"), {"username": "newplayer", "password": PASSWORD, "role": "gm", "is_staff": "on", "is_superuser": "on"})
        self.assertEqual(response.status_code, 302)
        user = User.objects.get(username="newplayer")
        self.assertEqual(user.role, User.Role.PLAYER)
        self.assertFalse(user.is_staff or user.is_superuser)
        self.assertNotEqual(user.password, PASSWORD)
        self.assertTrue(user.check_password(PASSWORD))

    def test_gm_cannot_disable_reset_or_demote_last_gm(self):
        self.sign_in(self.gm)
        for action in ("disable", "revoke", "enable"):
            self.assertEqual(self.client.post(reverse("account_action", args=[self.gm.pk, action]), {"role": "player", "is_active": ""}).status_code, 404)
        self.assertEqual(self.client.post(reverse("password_reset", args=[self.gm.pk]), {"password": PASSWORD}).status_code, 404)
        self.gm.refresh_from_db()
        self.assertTrue(self.gm.is_gm)

    def test_revoke_all_and_disable_reenable_never_revives_sessions(self):
        player1 = self.sign_in(self.one, Client())
        player2 = self.sign_in(self.one, Client())
        old_cookie = player1.cookies.copy()
        self.sign_in(self.gm)
        self.client.post(reverse("account_action", args=[self.one.pk, "revoke"]))
        self.assertEqual(player1.get(reverse("trainer_list")).status_code, 302)
        self.assertEqual(player2.get(reverse("trainer_list")).status_code, 302)
        self.sign_in(self.one, player1)
        old_cookie = player1.cookies.copy()
        self.client.post(reverse("account_action", args=[self.one.pk, "disable"]))
        self.client.post(reverse("account_action", args=[self.one.pk, "enable"]))
        player1.cookies = old_cookie
        self.assertEqual(player1.get(reverse("trainer_list")).status_code, 302)

    def test_password_reset_invalidates_existing_session(self):
        player = self.sign_in(self.one, Client())
        self.sign_in(self.gm)
        result = self.client.post(reverse("password_reset", args=[self.one.pk]), {"password": "Another-safe-password-328!"})
        self.assertEqual(result.status_code, 302)
        self.assertEqual(player.get(reverse("trainer_list")).status_code, 302)
        self.assertEqual(player.post(reverse("login"), {"username": self.one.username, "password": PASSWORD}).status_code, 200)

    def test_csrf_and_post_only(self):
        browser = Client(enforce_csrf_checks=True)
        login = browser.get(reverse("login"))
        token = login.cookies["csrftoken"].value
        browser.post(reverse("login"), {"username": self.gm.username, "password": PASSWORD, "csrfmiddlewaretoken": token})
        url = reverse("account_action", args=[self.one.pk, "disable"])
        self.assertEqual(browser.get(url).status_code, 405)
        self.assertEqual(browser.post(url).status_code, 403)
        self.one.refresh_from_db()
        self.assertTrue(self.one.is_active)

    def test_password_validation_and_required_owner(self):
        self.sign_in(self.gm)
        self.assertEqual(self.client.post(reverse("account_create"), {"username": "weak", "password": "123"}).status_code, 200)
        self.assertFalse(User.objects.filter(username="weak").exists())
        self.assertEqual(self.client.post(reverse("trainer_create"), {"name": "No owner"}).status_code, 200)
        self.assertFalse(Trainer.objects.filter(name="No owner").exists())

    def test_integrity(self):
        with self.assertRaises(IntegrityError), transaction.atomic():
            User.objects.create_user(username=self.one.username, password=PASSWORD)
        with self.assertRaises(IntegrityError), transaction.atomic():
            Trainer.objects.create(name="No owner", owner=None)
        with self.assertRaises(ProtectedError), transaction.atomic():
            self.one.delete()

    def test_bootstrap_rejects_existing_gm(self):
        with self.assertRaises(CommandError), patch("builtins.input") as ask:
            call_command("bootstrap_gm")
        ask.assert_not_called()

    def test_disabled_account_cannot_sign_in_or_use_existing_session(self):
        player = self.sign_in(self.one, Client())
        self.sign_in(self.gm)
        self.client.post(reverse("account_action", args=[self.one.pk, "disable"]))
        self.assertEqual(player.get(reverse("trainer_list")).status_code, 302)
        self.assertEqual(player.post(reverse("login"), {"username": self.one.username, "password": PASSWORD}).status_code, 200)

    def test_trainer_form_rejects_owner_forgery_and_archive_field(self):
        self.sign_in(self.gm)
        result = self.client.post(reverse("trainer_create"), {"name": "Valid", "owner": self.one.pk, "archived": "on"})
        self.assertEqual(result.status_code, 302)
        self.assertFalse(Trainer.objects.get(name="Valid").archived)
        result = self.client.post(reverse("trainer_create"), {"name": "Bad", "owner": "999999"})
        self.assertEqual(result.status_code, 200)
        self.assertFalse(Trainer.objects.filter(name="Bad").exists())

    def test_unauthenticated_access_is_redirected(self):
        for url in (reverse("account_list"), reverse("trainer_list"), reverse("trainer_detail", args=[self.first.pk])):
            self.assertEqual(self.client.get(url).status_code, 302)

    def test_bootstrap_creates_only_first_gm_without_default_password(self):
        self.gm.delete()
        with patch("builtins.input", return_value="syntheticgm"), patch("getpass.getpass", side_effect=[PASSWORD, PASSWORD]):
            call_command("bootstrap_gm", verbosity=0)
        gm = User.objects.get(username="syntheticgm")
        self.assertTrue(gm.is_gm)
        self.assertTrue(gm.check_password(PASSWORD))
        self.assertNotEqual(gm.password, PASSWORD)

    def test_test_database_has_required_initial_migrations(self):
        from django.db import connection
        from django.db.migrations.recorder import MigrationRecorder
        applied = MigrationRecorder(connection).applied_migrations()
        self.assertIn(("accounts", "0001_initial"), applied)
        self.assertIn(("trainers", "0001_initial"), applied)
        self.assertIn(("sessions", "0001_initial"), applied)
        self.assertIn(Trainer._meta.db_table, connection.introspection.table_names())
