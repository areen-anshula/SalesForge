from django.urls import path, include
from . import views

urlpatterns = [
    path('product_list/', views.products_list),
    path('product_list/<int:pk>/', views.product_detail),
    path('user/', views.user_info),
    path('category_list/', views.category_list),
    path('category/<int:pk>/', views.category_detail),
    path('cart_list/', views.cart_list),
    path('cart_detail/<int:pk>/', views.cart_detail),
    path('cart_item_list/', views.cart_item_list),
    path('order_list/', views.orders_list),
    path('order_detail/<int:pk>/', views.order_detail),
    path('order_item_list/<int:pk>/', views.order_item_list),
]