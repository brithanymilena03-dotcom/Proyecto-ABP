from django.shortcuts import render
from rest_framework import viewsets
from clientes.models import Cliente, Vehiculo
from taller.models import Mecanico, Servicio, OrdenTrabajo
from inventario.models import (
    Repuesto,
    DetalleRepuesto,
    MovimientoInventario
)

from .serializers import (
    ClienteSerializer,
    VehiculoSerializer,
    MecanicoSerializer,
    ServicioSerializer,
    OrdenTrabajoSerializer,
    RepuestoSerializer,
    DetalleRepuestoSerializer,
    MovimientoInventarioSerializer
)


class ClienteViewSet(viewsets.ModelViewSet):
    queryset = Cliente.objects.all()
    serializer_class = ClienteSerializer


class VehiculoViewSet(viewsets.ModelViewSet):
    queryset = Vehiculo.objects.select_related("cliente")
    serializer_class = VehiculoSerializer


class MecanicoViewSet(viewsets.ModelViewSet):
    queryset = Mecanico.objects.all()
    serializer_class = MecanicoSerializer


class ServicioViewSet(viewsets.ModelViewSet):
    queryset = Servicio.objects.all()
    serializer_class = ServicioSerializer


class OrdenTrabajoViewSet(viewsets.ModelViewSet):
    queryset = OrdenTrabajo.objects.select_related(
        "cliente", "vehiculo", "mecanico", "servicio"
    )
    serializer_class = OrdenTrabajoSerializer


class RepuestoViewSet(viewsets.ModelViewSet):
    queryset = Repuesto.objects.all()
    serializer_class = RepuestoSerializer


class DetalleRepuestoViewSet(viewsets.ModelViewSet):
    queryset = DetalleRepuesto.objects.all()
    serializer_class = DetalleRepuestoSerializer


class MovimientoInventarioViewSet(viewsets.ModelViewSet):
    queryset = MovimientoInventario.objects.all()
    serializer_class = MovimientoInventarioSerializer

