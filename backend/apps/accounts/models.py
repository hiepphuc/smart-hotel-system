from django.contrib.auth.models import AbstractUser
from django.db import models

from apps.common.enums import Role


class User(AbstractUser):
    role = models.CharField(max_length=20, choices=Role.choices, default=Role.CUSTOMER)
    phone = models.CharField(max_length=15, blank=True)
    special_requests = models.TextField(blank=True)

    def __str__(self):
        return self.username