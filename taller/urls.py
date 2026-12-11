from django.urls import path
from . import views

app_name = "taller"

urlpatterns = [
    path("mecanicos/", views.lista_mecanicos, name="lista_mecanicos"),
    path("mecanicos/registrar/", views.registrar_mecanico, name="registrar_mecanico"),
    path("servicios/", views.lista_servicios, name="lista_servicios"),
    path("servicios/registrar/", views.registrar_servicio, name="registrar_servicio"),
    path("ordenes/", views.lista_ordenes, name="lista_ordenes"),
    path("ordenes/registrar/", views.registrar_orden, name="registrar_orden"),
]
