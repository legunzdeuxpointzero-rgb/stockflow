from django.urls import path
from . import views

app_name = "sales"
urlpatterns = [
    path('', views.SaleListView.as_view(), name='list'),
    path('nouveau/', views.sale_create, name='create'),
    path('<int:pk>/', views.SaleDetailView.as_view(), name='detail'),
]
