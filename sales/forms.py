from django import forms
from django.forms import inlineformset_factory
from .models import Sale, SaleItem


class SaleForm(forms.ModelForm):
    class Meta:
        model = Sale
        fields = ["customer", "payment_method", "discount"]


class SaleItemForm(forms.ModelForm):
    class Meta:
        model = SaleItem
        fields = ["product", "quantity", "unit_price"]

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Le champ modèle "quantity" a default=1, ce qui devient l'initial du
        # champ de formulaire. Cela fait croire à Django que la ligne vide a
        # été modifiée. On neutralise cet initial pour les lignes vides.
        self.fields["quantity"].initial = None
        self.initial.pop("quantity", None)


SaleItemFormSet = inlineformset_factory(
    Sale, SaleItem, form=SaleItemForm, extra=3, can_delete=True
)
