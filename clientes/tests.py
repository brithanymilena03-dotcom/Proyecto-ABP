from django.test import TestCase
from .models import Cliente, Vehiculo


class ClienteTest(TestCase):

    def setUp(self):
        self.cliente = Cliente.objects.create(
            nombre="Carlos",
            apellido="Pérez",
            cedula="0912345678",
            telefono="0991234567",
            correo="carlos@example.com",
            direccion="Guayaquil"
        )

    def test_registrar_cliente(self):
        self.assertEqual(Cliente.objects.count(), 1)

    def test_nombre_cliente(self):
        self.assertEqual(str(self.cliente), "Carlos Pérez")


class VehiculoTest(TestCase):

    def setUp(self):
        self.cliente = Cliente.objects.create(
            nombre="Carlos",
            apellido="Pérez",
            cedula="0912345678",
            telefono="0991234567",
            correo="carlos@example.com",
            direccion="Guayaquil"
        )

        self.vehiculo = Vehiculo.objects.create(
            cliente=self.cliente,
            marca="Toyota",
            modelo="Corolla",
            anio=2020,
            placa="GBA1234",
            color="Gris",
            kilometraje=45000
        )

    def test_registrar_vehiculo(self):
        self.assertEqual(Vehiculo.objects.count(), 1)

    def test_vehiculo_pertenece_a_cliente(self):
        self.assertEqual(self.vehiculo.cliente, self.cliente)

