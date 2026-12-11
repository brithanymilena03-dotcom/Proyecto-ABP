from django.urls import path, include
from rest_framework.routers import DefaultRouter
from rest_framework.authtoken.views import obtain_auth_token

from .views import (
    ClienteViewSet,
    VehiculoViewSet,
    MecanicoViewSet,
    ServicioViewSet,
    OrdenTrabajoViewSet,
    RepuestoViewSet,
    DetalleRepuestoViewSet,
    MovimientoInventarioViewSet
)

router = DefaultRouter()

router.register("clientes", ClienteViewSet)
router.register("vehiculos", VehiculoViewSet)
router.register("mecanicos", MecanicoViewSet)
router.register("servicios", ServicioViewSet)
router.register("ordenes", OrdenTrabajoViewSet)
router.register("repuestos", RepuestoViewSet)
router.register("detalles-repuestos", DetalleRepuestoViewSet)
router.register("movimientos", MovimientoInventarioViewSet)

app_name = "api"

urlpatterns = [
    path("", include(router.urls)),
    path("token/", obtain_auth_token, name="obtener_token"),
]
