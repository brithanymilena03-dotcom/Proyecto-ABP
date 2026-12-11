from django.contrib import admin
from .models import Repuesto, DetalleRepuesto, MovimientoInventario

@admin.register(Repuesto)
class RepuestoAdmin(admin.ModelAdmin):
    list_display = (
        "codigo", "nombre", "marca",
        "precio_venta", "stock", "stock_minimo"
    )
    search_fields = ("codigo", "nombre", "marca")
    list_filter = ("activo",)


@admin.register(DetalleRepuesto)
class DetalleRepuestoAdmin(admin.ModelAdmin):
    list_display = (
        "orden", "repuesto", "cantidad",
        "precio_unitario"
    )


@admin.register(MovimientoInventario)
class MovimientoInventarioAdmin(admin.ModelAdmin):
    list_display = (
        "repuesto", "tipo", "cantidad", "fecha"
    )
    list_filter = ("tipo", "fecha")
