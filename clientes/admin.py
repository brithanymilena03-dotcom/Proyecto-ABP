from django.contrib import admin
from .models import Cliente, Vehiculo

@admin.register(Cliente)
class ClienteAdmin(admin.ModelAdmin):
    list_display = (
        "id", "nombre", "apellido",
        "cedula", "telefono", "correo"
    )
    search_fields = ("nombre", "apellido", "cedula")
    list_per_page = 10


@admin.register(Vehiculo)
class VehiculoAdmin(admin.ModelAdmin):
    list_display = (
        "id", "placa", "marca",
        "modelo", "anio", "cliente"
    )
    search_fields = ("placa", "marca", "modelo")
    list_filter = ("marca", "anio")
    list_per_page = 10
