from django.contrib.auth.decorators import login_required
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib import messages
from django.shortcuts import render, redirect
from django.urls import reverse
from django.views.generic import ListView, DetailView

from .models import Sale
from .forms import SaleForm, SaleItemFormSet


class SaleListView(LoginRequiredMixin, ListView):
    model = Sale
    template_name = "sales/sale_list.html"
    context_object_name = "sales"
    paginate_by = 25
    queryset = Sale.objects.select_related("customer", "employee")


class SaleDetailView(LoginRequiredMixin, DetailView):
    model = Sale
    template_name = "sales/sale_detail.html"
    context_object_name = "sale"


@login_required
def sale_create(request):
    if request.method == "POST":
        form = SaleForm(request.POST)
        if form.is_valid():
            sale = form.save(commit=False)
            sale.employee = request.user
            sale.save()
            formset = SaleItemFormSet(request.POST, instance=sale)
            if formset.is_valid():
                formset.save()
                messages.success(request, f"Vente {sale.invoice_number} enregistrée avec succès.")
                return redirect(reverse("sales:detail", args=[sale.pk]))
            else:
                sale.delete()
        else:
            formset = SaleItemFormSet(request.POST)
    else:
        form = SaleForm()
        formset = SaleItemFormSet()
    return render(request, "sales/sale_form.html", {"form": form, "formset": formset})
