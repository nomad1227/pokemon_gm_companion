from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):
    class Role(models.TextChoices):
        GM = "gm", "Game master"
        PLAYER = "player", "Player"

    role = models.CharField(max_length=6, choices=Role.choices, default=Role.PLAYER)
    session_version = models.PositiveBigIntegerField(default=0)

    @property
    def is_gm(self):
        return self.is_active and self.role == self.Role.GM
