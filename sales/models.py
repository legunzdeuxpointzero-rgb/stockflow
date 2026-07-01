from decimal import Decimal
from django.conf import settings
from django.db import models


class Sale(models.Model):
    class Status(models.TextChoices):
        VALIDATED = "VALIDATED", "Validée"
        CANCELLED = "CANCELLED", "Annulée"

    class PaymentMethod(models.TextChoices):
        CASH = "CASH", "Espèces"
        MOBILE_MONEY = "MOBILE_MONEY", "Mobile Money"
        CARD = "CARD", "Carte bancaire"

    invoice_number = models.CharField("N° Facture", max_length=30, unique=True, blank=True)
    customer = models.ForeignKey("customers.Customer", on_delete=models.SET_NULL, null=True, blank=True,
                                  related_name="sales", verbose_name="Client")
    employee = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True,
                                  related_name="sales", verbose_name="Employé")
    payment_method = models.CharField("Mode de paiement", max_length=20, choices=PaymentMethod.choices, default=PaymentMethod.CASH)
    discount = models.DecimalField("Réduction", max_digits=12, decimal_places=2, default=Decimal("0"))
    status = models.CharField("Statut", max_length=20, choices=Status.choices, default=Status.VALIDATED)
    created_at = models.DateTimeField("Date", auto_now_add=True)

    class Meta:
        verbose_name = "Vente"
        verbose_name_plural = "Ventes"
        ordering = ["-created_at"]

    def __str__(self):
        return self.invoice_number or f"Vente #{self.pk}"

    def save(self, *args, **kwargs):
        if not self.invoice_number:
            self.invoice_number = "TEMP"
            super().save(*args, **kwargs)
            self.invoice_number = f"FAC-{self.created_at.strftime('%Y%m%d')}-{self.pk:05d}"
            super().save(update_fields=["invoice_number"])
        else:
            super().save(*args, **kwargs)

    @property
    def subtotal(self):
        return sum((item.subtotal for item in self.items.all()), Decimal("0"))

    @property
    def total_amount(self):
        return self.subtotal - self.discount

    @property
    def profit(self):
        return sum((item.profit for item in self.items.all()), Decimal("0")) - self.discount


class SaleItem(models.Model):
    sale = models.ForeignKey(Sale, on_delete=models.CASCADE, related_name="items")
    product = models.ForeignKey("products.Product", on_delete=models.PROTECT, related_name="sale_items")
    quantity = models.PositiveIntegerField("Quantité", default=1)
    unit_price = models.DecimalField("Prix unitaire de vente", max_digits=12, decimal_places=2)
    unit_purchase_price = models.DecimalField("Prix unitaire d'achat", max_digits=12, decimal_places=2)

    class Meta:
        verbose_name = "Article vendu"
        verbose_name_plural = "Articles vendus"

    def __str__(self):
        return f"{self.product} x{self.quantity}"

    @property
    def subtotal(self):
        return self.unit_price * self.quantity

    @property
    def profit(self):
        return (self.unit_price - self.unit_purchase_price) * self.quantity

    def save(self, *args, **kwargs):
        is_new = self.pk is None
        if is_new:
            if not self.unit_price:
                self.unit_price = self.product.sale_price
            if not self.unit_purchase_price:
                self.unit_purchase_price = self.product.purchase_price
        super().save(*args, **kwargs)
        if is_new:
            from inventory.models import StockMovement
            StockMovement.objects.create(
                product=self.product,
                movement_type=StockMovement.MovementType.EXIT,
                quantity=self.quantity,
                note=f"Vente {self.sale.invoice_number if self.sale.invoice_number != 'TEMP' else self.sale_id}",
            )
