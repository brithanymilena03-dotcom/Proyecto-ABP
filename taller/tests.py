from django.test import TestCase
from .models import Mecanico, Servicio


class MecanicoTest(TestCase):

    def setUp(self):
        self.mecanico = Mecanico.objects.create(
            nombre="Andrés",
            apellido="López",
            especialidad="Mecánica automotriz",
            telefono="0987654321",
            correo="andres@example.com",
            activo=True
        )

    def test_registrar_mecanico(self):
        self.assertEqual(Mecanico.objects.count(), 1)

    def test_nombre_mecanico(self):
        self.assertEqual(str(self.mecanico), "Andrés López")


class ServicioTest(TestCase):

    def setUp(self):
        self.servicio = Servicio.objects.create(
            nombre="Mantenimiento general",
            descripcion="Revisión general del vehículo",
            precio=45.00,
            duracion_estimada=60,
            activo=True
        )

    def test_registrar_servicio(self):
        self.assertEqual(Servicio.objects.count(), 1)

    def test_nombre_servicio(self):
        self.assertEqual(str(self.servicio), "Mantenimiento general")

