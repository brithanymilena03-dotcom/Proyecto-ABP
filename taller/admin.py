from django.contrib import admin
from .models import Mecanico, Servicio, OrdenTrabajo

@admin.register(Mecanico)
class MecanicoAdmin(admin.ModelAdmin):
    list_display = (
        "id", "nombre", "apellido",
        "especialidad", "telefono", "activo"
    )
    search_fields = ("nombre", "apellido", "especialidad")
    list_filter = ("activo",)


@admin.register(Servicio)
class ServicioAdmin(admin.ModelAdmin):
    list_display = (
        "id", "nombre", "precio",
        "duracion_estimada", "activo"
    )
    search_fields = ("nombre",)
    list_filter = ("activo",)


@admin.register(OrdenTrabajo)
class OrdenTrabajoAdmin(admin.ModelAdmin):
    list_display = (
        "id", "cliente", "vehiculo",
        "mecanico", "servicio", "estado"
    )
    search_fields = (
        "cliente__nombre", "vehiculo__placa"
    )
    list_filter = ("estado", "fecha_ingreso")
