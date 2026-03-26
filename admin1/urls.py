from django.urls import path
from . import views

urlpatterns = [
    path('', views.login_view, name='login'),
    path('dashboard/', views.dashboard, name='dashboard'),

    path('menu/', views.menu_list, name='menu_list'),
    path('menu/add/', views.menu_add, name='menu_add'),
    path('menu/edit/<int:id>/', views.menu_edit, name='menu_edit'),
    path('menu/delete/<int:id>/', views.menu_delete, name='menu_delete'),

    path('orders/', views.order_list, name='order_list'),
    path('orders/add/', views.order_add, name='order_add'),
    path('orders/delete/<int:id>/', views.order_delete, name='order_delete'),
]
