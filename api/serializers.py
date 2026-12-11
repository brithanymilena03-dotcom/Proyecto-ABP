from rest_framework import serializers
from clientes.models import Cliente, Vehiculo
from taller.models import Mecanico, Servicio, OrdenTrabajo
from inventario.models import (
    Repuesto,
    DetalleRepuesto,
    MovimientoInventario
)


class ClienteSerializer(serializers.ModelSerializer):
    class Meta:
        model = Cliente
        fields = "__all__"
        read_only_fields = ["id", "fecha_registro"]


class VehiculoSerializer(serializers.ModelSerializer):
    class Meta:
        model = Vehiculo
        fields = "__all__"


class MecanicoSerializer(serializers.ModelSerializer):
    class Meta:
        model = Mecanico
        fields = "__all__"


class ServicioSerializer(serializers.ModelSerializer):
    class Meta:
        model = Servicio
        fields = "__all__"


class OrdenTrabajoSerializer(serializers.ModelSerializer):
    class Meta:
        model = OrdenTrabajo
        fields = "__all__"
        read_only_fields = ["id", "fecha_ingreso"]

    def validate(self, attrs):
        cliente = attrs.get(
            "cliente",
            getattr(self.instance, "cliente", None)
        )
        vehiculo = attrs.get(
            "vehiculo",
            getattr(self.instance, "vehiculo", None)
        )

        if cliente and vehiculo:
            if vehiculo.cliente_id != cliente.id:
                raise serializers.ValidationError(
                    "El vehículo no pertenece al cliente seleccionado."
                )

        return attrs


class RepuestoSerializer(serializers.ModelSerializer):
    class Meta:
        model = Repuesto
        fields = "__all__"


class DetalleRepuestoSerializer(serializers.ModelSerializer):
    class Meta:
        model = DetalleRepuesto
        fields = "__all__"

    def validate_cantidad(self, value):
        if value <= 0:
            raise serializers.ValidationError(
                "La cantidad debe ser mayor que cero."
            )
        return value


class MovimientoInventarioSerializer(serializers.ModelSerializer):
    class Meta:
        model = MovimientoInventario
        fields = "__all__"
