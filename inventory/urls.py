from django.urls import path
from . import views

app_name = "inventory"
urlpatterns = [
    path('', views.StockMovementListView.as_view(), name='list'),
    path('nouveau/', views.StockMovementCreateView.as_view(), name='create'),
]
