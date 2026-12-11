from django import forms
from .models import Repuesto


class RepuestoForm(forms.ModelForm):
    class Meta:
        model = Repuesto
        fields = [
            "codigo", "nombre", "descripcion",
            "marca", "precio_compra", "precio_venta",
            "stock", "stock_minimo", "activo"
        ]

    def clean(self):
        cleaned_data = super().clean()
        compra = cleaned_data.get("precio_compra")
        venta = cleaned_data.get("precio_venta")

        if compra is not None and venta is not None:
            if compra <= 0 or venta <= 0:
                raise forms.ValidationError(
                    "Los precios deben ser mayores que cero."
                )

            if venta < compra:
                raise forms.ValidationError(
                    "El precio de venta no puede ser "
                    "menor al precio de compra."
                )

        return cleaned_data
