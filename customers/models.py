from django.db import models


class Customer(models.Model):
    name = models.CharField("Nom", max_length=200)
    phone = models.CharField("Téléphone", max_length=30, blank=True)
    email = models.EmailField("Email", blank=True)
    address = models.CharField("Adresse", max_length=255, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "Client"
        verbose_name_plural = "Clients"
        ordering = ["name"]

    def __str__(self):
        return self.name

    @property
    def total_spent(self):
        from decimal import Decimal
        from sales.models import Sale
        return sum(
            (s.total_amount for s in self.sales.filter(status=Sale.Status.VALIDATED)),
            Decimal("0"),
        )

    @property
    def purchase_count(self):
        return self.sales.count()
