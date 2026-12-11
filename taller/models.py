from django.db import models
from clientes.models import Cliente, Vehiculo

class Mecanico(models.Model):
    nombre = models.CharField(max_length=100)
    apellido = models.CharField(max_length=100)
    especialidad = models.CharField(max_length=100)
    telefono = models.CharField(max_length=15)
    correo = models.EmailField(unique=True)
    activo = models.BooleanField(default=True)

    class Meta:
        verbose_name = "Mecánico"
        verbose_name_plural = "Mecánicos"
        ordering = ["apellido"]

    def __str__(self):
        return f"{self.nombre} {self.apellido}"


class Servicio(models.Model):
    nombre = models.CharField(max_length=100)
    descripcion = models.TextField()
    precio = models.DecimalField(max_digits=10, decimal_places=2)
    duracion_estimada = models.PositiveIntegerField(
        help_text="Duración estimada en minutos"
    )
    activo = models.BooleanField(default=True)

    class Meta:
        verbose_name = "Servicio"
        verbose_name_plural = "Servicios"
        ordering = ["nombre"]

    def __str__(self):
        return self.nombre


class OrdenTrabajo(models.Model):

    ESTADOS = [
        ("pendiente", "Pendiente"),
        ("diagnostico", "En diagnóstico"),
        ("proceso", "En reparación"),
        ("finalizado", "Finalizado"),
        ("entregado", "Entregado"),
    ]

    cliente = models.ForeignKey(
        Cliente,
        on_delete=models.PROTECT,
        related_name="ordenes"
    )

    vehiculo = models.ForeignKey(
        Vehiculo,
        on_delete=models.PROTECT,
        related_name="ordenes"
    )

    mecanico = models.ForeignKey(
        Mecanico,
        on_delete=models.PROTECT,
        related_name="ordenes"
    )

    servicio = models.ForeignKey(
        Servicio,
        on_delete=models.PROTECT,
        related_name="ordenes"
    )

    descripcion_problema = models.TextField()
    diagnostico = models.TextField(blank=True)
    fecha_ingreso = models.DateTimeField(auto_now_add=True)
    fecha_entrega = models.DateField(null=True, blank=True)

    estado = models.CharField(
        max_length=20,
        choices=ESTADOS,
        default="pendiente"
    )

    observaciones = models.TextField(blank=True)

    class Meta:
        verbose_name = "Orden de trabajo"
        verbose_name_plural = "Órdenes de trabajo"
        ordering = ["-fecha_ingreso"]

    def __str__(self):
        return f"Orden #{self.id} - {self.vehiculo}"