import getpass
from django.contrib.auth import get_user_model, password_validation
from django.core.exceptions import ValidationError
from django.core.management.base import BaseCommand, CommandError
from django.db import transaction


class Command(BaseCommand):
    help = "Create the first development GM using an interactive password prompt."

    def handle(self, *args, **options):
        User = get_user_model()
        if User.objects.filter(role=User.Role.GM).exists():
            raise CommandError("A GM already exists; bootstrap is only for the first GM.")
        username = input("Synthetic GM username: ").strip()
        user = User(username=username, role=User.Role.GM)
        try:
            user.full_clean(exclude=["password"])
            password = getpass.getpass("Password: ")
            if password != getpass.getpass("Confirm password: "):
                raise CommandError("Passwords do not match.")
            password_validation.validate_password(password, user)
        except ValidationError as exc:
            raise CommandError("; ".join(exc.messages)) from exc
        user.set_password(password)
        with transaction.atomic():
            if User.objects.filter(role=User.Role.GM).exists():
                raise CommandError("A GM already exists.")
            user.save()
        self.stdout.write(self.style.SUCCESS("Synthetic development GM created."))
