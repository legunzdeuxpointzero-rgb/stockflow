from django.urls import path
from . import views

app_name = "products"

urlpatterns = [
    path('', views.ProductListView.as_view(), name='list'),
    path('nouveau/', views.ProductCreateView.as_view(), name='create'),
    path('<int:pk>/', views.ProductDetailView.as_view(), name='detail'),
    path('<int:pk>/modifier/', views.ProductUpdateView.as_view(), name='update'),
    path('<int:pk>/supprimer/', views.ProductDeleteView.as_view(), name='delete'),
    path('categories/', views.CategoryListView.as_view(), name='category_list'),
    path('categories/nouveau/', views.CategoryCreateView.as_view(), name='category_create'),
    path('marques/', views.BrandListView.as_view(), name='brand_list'),
    path('marques/nouveau/', views.BrandCreateView.as_view(), name='brand_create'),
]
