from django.conf import settings
from django.db import models


class ExpenseCategory(models.Model):
    name = models.CharField("Nom", max_length=100, unique=True)

    class Meta:
        verbose_name = "Catégorie de dépense"
        verbose_name_plural = "Catégories de dépenses"
        ordering = ["name"]

    def __str__(self):
        return self.name


class Expense(models.Model):
    category = models.ForeignKey(ExpenseCategory, on_delete=models.PROTECT, related_name="expenses", verbose_name="Catégorie")
    amount = models.DecimalField("Montant", max_digits=12, decimal_places=2)
    description = models.CharField("Description", max_length=255, blank=True)
    date = models.DateField("Date")
    employee = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True, blank=True, verbose_name="Employé")
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "Dépense"
        verbose_name_plural = "Dépenses"
        ordering = ["-date"]

    def __str__(self):
        return f"{self.category} - {self.amount} FCFA ({self.date})"
