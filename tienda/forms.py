from django import forms

from .models import Pedido


class PedidoForm(forms.ModelForm):
    """Valida en el servidor los mismos datos que el navegador ya valida."""

    terminos = forms.BooleanField(required=True)

    class Meta:
        model = Pedido
        fields = [
            "nombre", "correo", "telefono", "arreglo", "cantidad",
            "fecha_entrega", "direccion", "mensaje", "pago",
        ]
