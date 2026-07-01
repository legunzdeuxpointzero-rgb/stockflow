from django.contrib import admin
from .models import Customer


@admin.register(Customer)
class CustomerAdmin(admin.ModelAdmin):
    list_display = ("name", "phone", "email", "purchase_count", "total_spent")
    search_fields = ("name", "phone", "email")
