import json
from datetime import timedelta
from decimal import Decimal

from django.contrib.auth.decorators import login_required
from django.db.models import Sum, F
from django.utils import timezone

from sales.models import Sale, SaleItem
from expenses.models import Expense
from products.models import Product


@login_required
def dashboard_home(request):
    today = timezone.localdate()
    month_start = today.replace(day=1)

    sales_today = Sale.objects.filter(created_at__date=today, status=Sale.Status.VALIDATED)
    sales_month = Sale.objects.filter(created_at__date__gte=month_start, status=Sale.Status.VALIDATED)

    ca_today = sum((s.total_amount for s in sales_today), Decimal("0"))
    ca_month = sum((s.total_amount for s in sales_month), Decimal("0"))
    nb_sales_month = sales_month.count()

    products = Product.objects.filter(is_active=True)
    total_stock_qty = products.aggregate(total=Sum("quantity"))["total"] or 0
    low_stock_products = [p for p in products if p.is_low_stock]

    expenses_month = Expense.objects.filter(date__gte=month_start, date__lte=today)
    total_expenses_month = expenses_month.aggregate(total=Sum("amount"))["total"] or Decimal("0")

    gross_profit_month = sum((s.profit for s in sales_month), Decimal("0"))
    net_profit_month = gross_profit_month - total_expenses_month

    # Ventes des 7 derniers jours pour le graphique
    days = [today - timedelta(days=i) for i in range(6, -1, -1)]
    daily_sales = []
    for d in days:
        total = sum(
            (s.total_amount for s in Sale.objects.filter(created_at__date=d, status=Sale.Status.VALIDATED)),
            Decimal("0"),
        )
        daily_sales.append(float(total))
    chart_labels = [d.strftime("%d/%m") for d in days]

    # Répartition des dépenses du mois par catégorie
    expense_breakdown = (
        expenses_month.values("category__name")
        .annotate(total=Sum("amount"))
        .order_by("-total")
    )
    expense_labels = [e["category__name"] for e in expense_breakdown]
    expense_values = [float(e["total"]) for e in expense_breakdown]

    top_products = (
        SaleItem.objects.filter(sale__created_at__date__gte=month_start, sale__status=Sale.Status.VALIDATED)
        .values("product__name")
        .annotate(qty=Sum("quantity"))
        .order_by("-qty")[:10]
    )

    context = {
        "ca_today": ca_today,
        "ca_month": ca_month,
        "nb_sales_month": nb_sales_month,
        "total_stock_qty": total_stock_qty,
        "low_stock_products": low_stock_products,
        "total_expenses_month": total_expenses_month,
        "gross_profit_month": gross_profit_month,
        "net_profit_month": net_profit_month,
        "chart_labels": json.dumps(chart_labels),
        "chart_values": json.dumps(daily_sales),
        "expense_labels": json.dumps(expense_labels),
        "expense_values": json.dumps(expense_values),
        "top_products": top_products,
    }
    return render_dashboard(request, context)


def render_dashboard(request, context):
    from django.shortcuts import render
    return render(request, "dashboard/home.html", context)
