from django import forms
from .models import Mecanico, Servicio, OrdenTrabajo


class MecanicoForm(forms.ModelForm):
    class Meta:
        model = Mecanico
        fields = [
            "nombre", "apellido", "especialidad",
            "telefono", "correo", "activo"
        ]


class ServicioForm(forms.ModelForm):
    class Meta:
        model = Servicio
        fields = [
            "nombre", "descripcion", "precio",
            "duracion_estimada", "activo"
        ]

    def clean_precio(self):
        precio = self.cleaned_data["precio"]

        if precio <= 0:
            raise forms.ValidationError(
                "El precio debe ser mayor que cero."
            )

        return precio


class OrdenTrabajoForm(forms.ModelForm):
    class Meta:
        model = OrdenTrabajo
        fields = [
            "cliente", "vehiculo", "mecanico",
            "servicio", "descripcion_problema",
            "diagnostico", "fecha_entrega",
            "estado", "observaciones"
        ]

    def clean(self):
        cleaned_data = super().clean()
        cliente = cleaned_data.get("cliente")
        vehiculo = cleaned_data.get("vehiculo")

        if cliente and vehiculo:
            if vehiculo.cliente_id != cliente.id:
                raise forms.ValidationError(
                    "El vehículo seleccionado no pertenece "
                    "al cliente indicado."
                )

        return cleaned_data
