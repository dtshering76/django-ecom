from django.urls import path
from . import views
urlpatterns = [
    path('', views.cart_summary, name='cart-summary'),
    path('add/<int:pk>/', views.cart_add, name='cart-add'),
    path('delete/<int:pk>/', views.cart_delete, name='cart-delete'),
    path('update/<int:pk>/', views.cart_update, name='cart-update'),
]