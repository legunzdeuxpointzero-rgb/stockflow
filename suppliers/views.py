from django.contrib.auth.mixins import LoginRequiredMixin
from django.urls import reverse_lazy
from django.views.generic import ListView, CreateView
from .models import Supplier


class SupplierListView(LoginRequiredMixin, ListView):
    model = Supplier
    template_name = "suppliers/supplier_list.html"
    context_object_name = "suppliers"
    paginate_by = 25


class SupplierCreateView(LoginRequiredMixin, CreateView):
    model = Supplier
    template_name = "suppliers/supplier_form.html"
    fields = ["name", "phone", "email", "address"]
    success_url = reverse_lazy("suppliers:list")
