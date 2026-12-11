from django.db import models
from taller.models import OrdenTrabajo

class Repuesto(models.Model):
    codigo = models.CharField(max_length=20, unique=True)
    nombre = models.CharField(max_length=100)
    descripcion = models.TextField(blank=True)
    marca = models.CharField(max_length=60)
    precio_compra = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )
    precio_venta = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )
    stock = models.PositiveIntegerField(default=0)
    stock_minimo = models.PositiveIntegerField(default=5)
    activo = models.BooleanField(default=True)

    class Meta:
        verbose_name = "Repuesto"
        verbose_name_plural = "Repuestos"
        ordering = ["nombre"]

    def __str__(self):
        return f"{self.codigo} - {self.nombre}"


class DetalleRepuesto(models.Model):
    orden = models.ForeignKey(
        OrdenTrabajo,
        on_delete=models.CASCADE,
        related_name="repuestos"
    )

    repuesto = models.ForeignKey(
        Repuesto,
        on_delete=models.PROTECT,
        related_name="detalles"
    )

    cantidad = models.PositiveIntegerField()
    precio_unitario = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )

    class Meta:
        verbose_name = "Detalle de repuesto"
        verbose_name_plural = "Detalles de repuestos"
        constraints = [
            models.UniqueConstraint(
                fields=["orden", "repuesto"],
                name="repuesto_unico_por_orden"
            )
        ]

    def __str__(self):
        return f"{self.repuesto.nombre} - {self.cantidad}"

    @property
    def subtotal(self):
        return self.cantidad * self.precio_unitario


class MovimientoInventario(models.Model):

    TIPOS = [
        ("entrada", "Entrada"),
        ("salida", "Salida"),
        ("ajuste", "Ajuste"),
    ]

    repuesto = models.ForeignKey(
        Repuesto,
        on_delete=models.PROTECT,
        related_name="movimientos"
    )

    tipo = models.CharField(
        max_length=10,
        choices=TIPOS
    )

    cantidad = models.PositiveIntegerField()
    fecha = models.DateTimeField(auto_now_add=True)
    motivo = models.TextField()

    class Meta:
        verbose_name = "Movimiento de inventario"
        verbose_name_plural = "Movimientos de inventario"
        ordering = ["-fecha"]

    def __str__(self):
        return f"{self.tipo} - {self.repuesto.nombre}"
