from django.test import TestCase
from .models import Repuesto


class RepuestoTest(TestCase):

    def setUp(self):
        self.repuesto = Repuesto.objects.create(
            codigo="REP001",
            nombre="Filtro de aceite",
            descripcion="Filtro para mantenimiento de motor",
            marca="Bosch",
            precio_compra=8.00,
            precio_venta=12.00,
            stock=20,
            stock_minimo=5,
            activo=True
        )

    def test_registrar_repuesto(self):
        self.assertEqual(Repuesto.objects.count(), 1)

    def test_nombre_repuesto(self):
        self.assertEqual(
            str(self.repuesto),
            "REP001 - Filtro de aceite"
        )

    def test_precio_venta_mayor_que_compra(self):
        self.assertGreater(
            self.repuesto.precio_venta,
            self.repuesto.precio_compra
        )

    def test_stock_repuesto(self):
        self.assertEqual(self.repuesto.stock, 20)
