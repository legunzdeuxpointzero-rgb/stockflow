from django.urls import path
from . import views

app_name = "suppliers"
urlpatterns = [
    path('', views.SupplierListView.as_view(), name='list'),
    path('nouveau/', views.SupplierCreateView.as_view(), name='create'),
]
