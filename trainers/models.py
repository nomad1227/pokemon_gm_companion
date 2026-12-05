from django.conf import settings
from django.db import models


class Trainer(models.Model):
    name = models.CharField(max_length=150)
    owner = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.PROTECT, related_name="trainers")
    archived = models.BooleanField(default=False)

    def __str__(self):
        return self.name
