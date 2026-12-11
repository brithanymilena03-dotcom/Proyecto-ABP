from django.urls import path
from . import views

app_name = "clientes"

urlpatterns = [
    path("", views.lista_clientes, name="lista_clientes"),
    path("registrar/", views.registrar_cliente, name="registrar_cliente"),
    path("vehiculos/", views.lista_vehiculos, name="lista_vehiculos"),
    path("vehiculos/registrar/", views.registrar_vehiculo, name="registrar_vehiculo"),
]
