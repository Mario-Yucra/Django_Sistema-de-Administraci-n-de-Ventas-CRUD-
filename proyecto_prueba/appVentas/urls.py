from django.contrib import admin
from django.urls import path, include
#from appVentas import views
from . import views

urlpatterns = [
    path('', views.pagina_inicial, name='pagina_inicial'),  # Página inicial
    path('logout/', views.custom_logout, name='custom_logout'),
    # cliente
    path('Clientes/', views.listar_clientes, name='listar_clientes'),
    path('nuevo_cliente/', views.crear_cliente, name='crear_cliente'),
    path('eliminar_cliente/<int:id>', views.eliminar_cliente, name='eliminar_cliente'),
    path('actualizar_cliente/<int:id>', views.actualizar_cliente, name='actualizar_cliente'),
    # tienda
    path('Tiendas/', views.listar_tiendas, name='listar_tiendas'),
    path('nuevo_tienda/', views.crear_tienda, name='crear_tienda'),
    path('eliminar_tienda/<int:id>', views.eliminar_tienda, name='eliminar_tienda'),
    path('actualizar_tienda/<int:id>', views.actualizar_tienda, name='actualizar_tienda'),
    # compras
    path('Compras/', views.listar_compras, name='listar_compras'),
    path('nuevo_compra/', views.crear_compra, name='crear_compra'),
    path('eliminar_compra/<int:id>', views.eliminar_compra, name='eliminar_compra'),
    path('actualizar_compra/<int:id>', views.actualizar_compra, name='actualizar_compra'),
    ]