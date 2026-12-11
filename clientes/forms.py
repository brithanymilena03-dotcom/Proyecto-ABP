from django import forms
from .models import Cliente, Vehiculo


class ClienteForm(forms.ModelForm):

    class Meta:
        model = Cliente
        fields = [
            "nombre", "apellido", "cedula",
            "telefono", "correo", "direccion"
        ]

    def clean_cedula(self):
        cedula = self.cleaned_data["cedula"].strip()

        if not cedula.isdigit() or len(cedula) != 10:
            raise forms.ValidationError(
                "La cédula debe contener exactamente 10 números."
            )

        return cedula


class VehiculoForm(forms.ModelForm):

    class Meta:
        model = Vehiculo
        fields = [
            "cliente", "marca", "modelo",
            "anio", "placa", "color", "kilometraje"
        ]
        labels = {
            "anio": "Año",
        }

    def clean_placa(self):
        placa = self.cleaned_data["placa"].strip().upper()

        if len(placa) < 6:
            raise forms.ValidationError(
                "La placa debe tener al menos 6 caracteres."
            )

        return placa

    def clean_anio(self):
        anio = self.cleaned_data["anio"]

        if anio < 1950 or anio > 2026:
            raise forms.ValidationError(
                "Ingrese un año válido entre 1950 y 2026."
            )

        return anio
