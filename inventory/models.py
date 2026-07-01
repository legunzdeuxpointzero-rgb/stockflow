from django.conf import settings
from django.db import models


class StockMovement(models.Model):
    class MovementType(models.TextChoices):
        ENTRY = "ENTRY", "Entrée (achat fournisseur)"
        EXIT = "EXIT", "Sortie (vente)"
        ADJUSTMENT = "ADJUSTMENT", "Ajustement / inventaire"
        RETURN = "RETURN", "Retour"

    product = models.ForeignKey("products.Product", on_delete=models.CASCADE, related_name="movements", verbose_name="Produit")
    movement_type = models.CharField("Type", max_length=20, choices=MovementType.choices)
    quantity = models.IntegerField("Quantité")
    unit_purchase_price = models.DecimalField("Prix d'achat unitaire", max_digits=12, decimal_places=2, null=True, blank=True)
    note = models.CharField("Note", max_length=255, blank=True)
    created_by = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True, blank=True)
    created_at = models.DateTimeField("Date", auto_now_add=True)

    class Meta:
        verbose_name = "Mouvement de stock"
        verbose_name_plural = "Mouvements de stock"
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.get_movement_type_display()} - {self.product} ({self.quantity})"

    def save(self, *args, **kwargs):
        is_new = self.pk is None
        super().save(*args, **kwargs)
        if is_new:
            product = self.product
            if self.movement_type == self.MovementType.ENTRY:
                product.quantity += self.quantity
                if self.unit_purchase_price:
                    product.purchase_price = self.unit_purchase_price
            elif self.movement_type in (self.MovementType.EXIT,):
                product.quantity = max(0, product.quantity - self.quantity)
            elif self.movement_type == self.MovementType.RETURN:
                product.quantity += self.quantity
            elif self.movement_type == self.MovementType.ADJUSTMENT:
                product.quantity = self.quantity
            product.save(update_fields=["quantity", "purchase_price"])
