from django.db import models
from django.urls import reverse


class Category(models.Model):
    name = models.CharField("Nom", max_length=100, unique=True)
    image = models.ImageField("Image", upload_to="categories/", blank=True, null=True)
    description = models.TextField("Description", blank=True)

    class Meta:
        verbose_name = "Catégorie"
        verbose_name_plural = "Catégories"
        ordering = ["name"]

    def __str__(self):
        return self.name


class Brand(models.Model):
    name = models.CharField("Nom", max_length=100, unique=True)
    logo = models.ImageField("Logo", upload_to="brands/", blank=True, null=True)

    class Meta:
        verbose_name = "Marque"
        verbose_name_plural = "Marques"
        ordering = ["name"]

    def __str__(self):
        return self.name


class Product(models.Model):
    class Sex(models.TextChoices):
        HOMME = "H", "Homme"
        FEMME = "F", "Femme"
        ENFANT = "E", "Enfant"
        UNISEXE = "U", "Unisexe"

    name = models.CharField("Nom", max_length=200)
    photo = models.ImageField("Photo", upload_to="products/", blank=True, null=True)
    category = models.ForeignKey(Category, on_delete=models.PROTECT, related_name="products", verbose_name="Catégorie")
    brand = models.ForeignKey(Brand, on_delete=models.PROTECT, related_name="products", verbose_name="Marque")
    supplier = models.ForeignKey("suppliers.Supplier", on_delete=models.SET_NULL, null=True, blank=True,
                                  related_name="products", verbose_name="Fournisseur")
    size = models.CharField("Taille", max_length=20, blank=True)
    color = models.CharField("Couleur", max_length=50, blank=True)
    sex = models.CharField("Sexe", max_length=1, choices=Sex.choices, default=Sex.UNISEXE)
    purchase_price = models.DecimalField("Prix d'achat", max_digits=12, decimal_places=2)
    sale_price = models.DecimalField("Prix de vente", max_digits=12, decimal_places=2)
    quantity = models.PositiveIntegerField("Quantité en stock", default=0)
    low_stock_threshold = models.PositiveIntegerField("Seuil d'alerte", default=5)
    reference = models.CharField("Référence", max_length=50, unique=True)
    barcode = models.CharField("Code-barres", max_length=50, blank=True, unique=True, null=True)
    entry_date = models.DateField("Date d'entrée", auto_now_add=True)
    is_active = models.BooleanField("Actif", default=True)

    class Meta:
        verbose_name = "Produit"
        verbose_name_plural = "Produits"
        ordering = ["-entry_date"]

    def __str__(self):
        return f"{self.name} ({self.reference})"

    def get_absolute_url(self):
        return reverse("products:detail", args=[self.pk])

    @property
    def is_low_stock(self):
        return self.quantity <= self.low_stock_threshold

    @property
    def margin(self):
        return self.sale_price - self.purchase_price
