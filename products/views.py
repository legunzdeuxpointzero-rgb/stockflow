from django.contrib.auth.mixins import LoginRequiredMixin
from django.urls import reverse_lazy
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from django.db.models import Q

from .models import Product, Category, Brand


class ProductListView(LoginRequiredMixin, ListView):
    model = Product
    template_name = "products/product_list.html"
    context_object_name = "products"
    paginate_by = 20

    def get_queryset(self):
        qs = Product.objects.select_related("category", "brand").filter(is_active=True)
        q = self.request.GET.get("q")
        if q:
            qs = qs.filter(
                Q(name__icontains=q) | Q(reference__icontains=q) | Q(barcode__icontains=q)
                | Q(category__name__icontains=q) | Q(brand__name__icontains=q) | Q(color__icontains=q)
            )
        return qs


class ProductDetailView(LoginRequiredMixin, DetailView):
    model = Product
    template_name = "products/product_detail.html"
    context_object_name = "product"


class ProductCreateView(LoginRequiredMixin, CreateView):
    model = Product
    template_name = "products/product_form.html"
    fields = ["name", "photo", "category", "brand", "supplier", "size", "color", "sex",
              "purchase_price", "sale_price", "quantity", "low_stock_threshold",
              "reference", "barcode"]
    success_url = reverse_lazy("products:list")


class ProductUpdateView(LoginRequiredMixin, UpdateView):
    model = Product
    template_name = "products/product_form.html"
    fields = ["name", "photo", "category", "brand", "supplier", "size", "color", "sex",
              "purchase_price", "sale_price", "quantity", "low_stock_threshold",
              "reference", "barcode", "is_active"]
    success_url = reverse_lazy("products:list")


class ProductDeleteView(LoginRequiredMixin, DeleteView):
    model = Product
    template_name = "products/product_confirm_delete.html"
    success_url = reverse_lazy("products:list")


class CategoryListView(LoginRequiredMixin, ListView):
    model = Category
    template_name = "products/category_list.html"
    context_object_name = "categories"


class CategoryCreateView(LoginRequiredMixin, CreateView):
    model = Category
    template_name = "products/category_form.html"
    fields = ["name", "image", "description"]
    success_url = reverse_lazy("products:category_list")


class BrandListView(LoginRequiredMixin, ListView):
    model = Brand
    template_name = "products/brand_list.html"
    context_object_name = "brands"


class BrandCreateView(LoginRequiredMixin, CreateView):
    model = Brand
    template_name = "products/brand_form.html"
    fields = ["name", "logo"]
    success_url = reverse_lazy("products:brand_list")
