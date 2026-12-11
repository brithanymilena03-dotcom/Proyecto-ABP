from django.shortcuts import render,redirect
from .models import Mecanico, Servicio, OrdenTrabajo
from .forms import MecanicoForm, ServicioForm, OrdenTrabajoForm

def lista_mecanicos(request):
    datos = Mecanico.objects.all()
    filas = [
        [m.id, m.nombre, m.apellido, m.especialidad, m.telefono, "Activo" if m.activo else "Inactivo"]
        for m in datos
    ]

    return render(request, "comun/listado.html", {
        "titulo": "Gestión de mecánicos",
        "descripcion": "Personal técnico del taller.",
        "columnas": ["ID", "Nombre", "Apellido", "Especialidad", "Teléfono", "Estado"],
        "filas": filas,
        "enlace_crear": "taller:registrar_mecanico"
    })


def registrar_mecanico(request):
    form = MecanicoForm(request.POST or None)

    if request.method == "POST" and form.is_valid():
        form.save()
        return redirect("taller:lista_mecanicos")

    return render(request, "comun/formulario.html", {
        "form": form,
        "titulo": "Registrar mecánico",
        "volver": "taller:lista_mecanicos"
    })


def lista_servicios(request):
    datos = Servicio.objects.all()
    filas = [
        [s.id, s.nombre, s.precio, s.duracion_estimada, "Activo" if s.activo else "Inactivo"]
        for s in datos
    ]

    return render(request, "comun/listado.html", {
        "titulo": "Gestión de servicios",
        "descripcion": "Servicios ofrecidos por el taller.",
        "columnas": ["ID", "Servicio", "Precio", "Duración (min)", "Estado"],
        "filas": filas,
        "enlace_crear": "taller:registrar_servicio"
    })


def registrar_servicio(request):
    form = ServicioForm(request.POST or None)

    if request.method == "POST" and form.is_valid():
        form.save()
        return redirect("taller:lista_servicios")

    return render(request, "comun/formulario.html", {
        "form": form,
        "titulo": "Registrar servicio",
        "volver": "taller:lista_servicios"
    })


def lista_ordenes(request):
    datos = OrdenTrabajo.objects.select_related(
        "cliente", "vehiculo", "mecanico", "servicio"
    )

    filas = [
        [o.id, o.cliente, o.vehiculo.placa, o.mecanico,
         o.servicio, o.estado]
        for o in datos
    ]

    return render(request, "comun/listado.html", {
        "titulo": "Órdenes de trabajo",
        "descripcion": "Seguimiento de reparaciones y mantenimientos.",
        "columnas": ["N.º", "Cliente", "Placa", "Mecánico", "Servicio", "Estado"],
        "filas": filas,
        "enlace_crear": "taller:registrar_orden"
    })


def registrar_orden(request):
    form = OrdenTrabajoForm(request.POST or None)

    if request.method == "POST" and form.is_valid():
        form.save()
        return redirect("taller:lista_ordenes")

    return render(request, "comun/formulario.html", {
        "form": form,
        "titulo": "Crear orden de trabajo",
        "volver": "taller:lista_ordenes"
    })