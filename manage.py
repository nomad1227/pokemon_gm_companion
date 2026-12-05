#!/usr/bin/env python
"""Run development commands using the project's isolated settings."""
import os
import sys


def main():
    if os.environ.get("DJANGO_SETTINGS_MODULE", "companion.settings") != "companion.settings":
        sys.exit("Only the isolated development settings are supported.")
    if any(arg == "--settings" or arg.startswith("--settings=") for arg in sys.argv[1:]):
        sys.exit("Selecting alternative settings is not supported.")
    os.environ["DJANGO_SETTINGS_MODULE"] = "companion.settings"
    from django.core.management import execute_from_command_line

    execute_from_command_line(sys.argv)


if __name__ == "__main__":
    main()
