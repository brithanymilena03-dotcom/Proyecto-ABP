from django.urls import path
from . import views

app_name = "inventario"

urlpatterns = [
    path("repuestos/", views.lista_repuestos, name="lista_repuestos"),
    path("repuestos/registrar/", views.registrar_repuesto, name="registrar_repuesto"),
]
