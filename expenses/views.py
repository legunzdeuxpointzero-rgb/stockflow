from django.contrib.auth.mixins import LoginRequiredMixin
from django.urls import reverse_lazy
from django.views.generic import ListView, CreateView
from .models import Expense


class ExpenseListView(LoginRequiredMixin, ListView):
    model = Expense
    template_name = "expenses/expense_list.html"
    context_object_name = "expenses"
    paginate_by = 25
    queryset = Expense.objects.select_related("category", "employee")


class ExpenseCreateView(LoginRequiredMixin, CreateView):
    model = Expense
    template_name = "expenses/expense_form.html"
    fields = ["category", "amount", "description", "date"]
    success_url = reverse_lazy("expenses:list")

    def form_valid(self, form):
        form.instance.employee = self.request.user
        return super().form_valid(form)
