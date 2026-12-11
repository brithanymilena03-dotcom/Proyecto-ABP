from django.shortcuts import render,redirect
from .models import Cliente, Vehiculo
from .forms import ClienteForm, VehiculoForm

def lista_clientes(request):
    datos = Cliente.objects.all()
    filas = [
        [c.id, c.nombre, c.apellido, c.cedula, c.telefono, c.correo]
        for c in datos
    ]

    return render(request, "comun/listado.html", {
        "titulo": "Gestión de clientes",
        "descripcion": "Administración de propietarios registrados.",
        "columnas": ["ID", "Nombre", "Apellido", "Cédula", "Teléfono", "Correo"],
        "filas": filas,
        "enlace_crear": "clientes:registrar_cliente"
    })


def registrar_cliente(request):
    form = ClienteForm(request.POST or None)

    if request.method == "POST" and form.is_valid():
        form.save()
        return redirect("clientes:lista_clientes")

    return render(request, "comun/formulario.html", {
        "form": form,
        "titulo": "Registrar cliente",
        "volver": "clientes:lista_clientes"
    })


def lista_vehiculos(request):
    datos = Vehiculo.objects.select_related("cliente")
    filas = [
        [v.id, v.placa, v.marca, v.modelo, v.anio, v.cliente]
        for v in datos
    ]

    return render(request, "comun/listado.html", {
        "titulo": "Gestión de vehículos",
        "descripcion": "Vehículos registrados en el taller.",
        "columnas": ["ID", "Placa", "Marca", "Modelo", "Año", "Propietario"],
        "filas": filas,
        "enlace_crear": "clientes:registrar_vehiculo"
    })


def registrar_vehiculo(request):
    form = VehiculoForm(request.POST or None)

    if request.method == "POST" and form.is_valid():
        form.save()
        return redirect("clientes:lista_vehiculos")

    return render(request, "comun/formulario.html", {
        "form": form,
        "titulo": "Registrar vehículo",
        "volver": "clientes:lista_vehiculos"
    })