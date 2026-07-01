from django.contrib.auth.mixins import LoginRequiredMixin
from django.urls import reverse_lazy
from django.views.generic import ListView, CreateView
from .models import StockMovement


class StockMovementListView(LoginRequiredMixin, ListView):
    model = StockMovement
    template_name = "inventory/movement_list.html"
    context_object_name = "movements"
    paginate_by = 30
    queryset = StockMovement.objects.select_related("product", "created_by")


class StockMovementCreateView(LoginRequiredMixin, CreateView):
    model = StockMovement
    template_name = "inventory/movement_form.html"
    fields = ["product", "movement_type", "quantity", "unit_purchase_price", "note"]
    success_url = reverse_lazy("inventory:list")

    def form_valid(self, form):
        form.instance.created_by = self.request.user
        return super().form_valid(form)
