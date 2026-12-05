from django.urls import path
from . import views

urlpatterns = [
    path('', views.catalog_view, name='catalog'),
    path('<int:pk>/', views.product_detail, name='product_detail'),
    # --- НОВЫЕ МАРШРУТЫ ---
    path('cart/', views.cart_detail, name='cart_detail'),
    path('add-to-cart/<int:pk>/', views.add_to_cart, name='add_to_cart'),
    path('checkout/', views.checkout, name='checkout'),
]
