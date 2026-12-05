"""Keep the initial development server on the local machine."""
from django.contrib.staticfiles.management.commands.runserver import Command as StaticRunserver
from django.conf import settings
from django.core.management.base import CommandError


class Command(StaticRunserver):
    def handle(self, *args, **options):
        address = options.get("addrport")
        if address and not (address.isdecimal() or address.startswith(("127.0.0.1:", "localhost:", "[::1]:"))):
            raise CommandError("The development server may only listen on localhost.")
        settings.DATA_DIR.mkdir(parents=True, exist_ok=True)
        return super().handle(*args, **options)
