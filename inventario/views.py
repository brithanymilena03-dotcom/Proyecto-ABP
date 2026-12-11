from django.shortcuts import render,redirect
from .models import Repuesto
from .forms import RepuestoForm

def lista_repuestos(request):
    datos = Repuesto.objects.all()

    filas = [
        [r.codigo, r.nombre, r.marca, r.precio_venta,
         r.stock, r.stock_minimo]
        for r in datos
    ]

    return render(request, "comun/listado.html", {
        "titulo": "Control de inventario",
        "descripcion": "Administración de repuestos y existencias.",
        "columnas": ["Código", "Nombre", "Marca", "Precio", "Stock", "Stock mínimo"],
        "filas": filas,
        "enlace_crear": "inventario:registrar_repuesto"
    })


def registrar_repuesto(request):
    form = RepuestoForm(request.POST or None)

    if request.method == "POST" and form.is_valid():
        form.save()
        return redirect("inventario:lista_repuestos")

    return render(request, "comun/formulario.html", {
        "form": form,
        "titulo": "Registrar repuesto",
        "volver": "inventario:lista_repuestos"
    })