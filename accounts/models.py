from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):
    class Role(models.TextChoices):
        ADMIN = "ADMIN", "Administrateur"
        CAISSIER = "CAISSIER", "Caissier"
        STOCK = "STOCK", "Gestionnaire de stock"
        COMPTABLE = "COMPTABLE", "Comptable"

    role = models.CharField(max_length=20, choices=Role.choices, default=Role.CAISSIER)
    phone = models.CharField(max_length=30, blank=True)

    @property
    def is_admin(self):
        return self.role == self.Role.ADMIN or self.is_superuser

    @property
    def is_caissier(self):
        return self.role == self.Role.CAISSIER

    @property
    def is_stock_manager(self):
        return self.role == self.Role.STOCK

    @property
    def is_comptable(self):
        return self.role == self.Role.COMPTABLE

    def __str__(self):
        return self.get_full_name() or self.username
