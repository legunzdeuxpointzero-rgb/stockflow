from django.contrib import admin
from .models import Category, Brand, Product


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ("name",)
    search_fields = ("name",)


@admin.register(Brand)
class BrandAdmin(admin.ModelAdmin):
    list_display = ("name",)
    search_fields = ("name",)


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ("name", "reference", "category", "brand", "size", "color", "sale_price", "quantity", "is_low_stock")
    list_filter = ("category", "brand", "sex", "is_active")
    search_fields = ("name", "reference", "barcode")

    @admin.display(boolean=True, description="Stock faible")
    def is_low_stock(self, obj):
        return obj.is_low_stock
