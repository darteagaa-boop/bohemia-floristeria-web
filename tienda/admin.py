from django.contrib import admin

from .models import Pedido


@admin.register(Pedido)
class PedidoAdmin(admin.ModelAdmin):
    list_display = ("nombre", "arreglo", "cantidad", "fecha_entrega", "estado")
    list_filter = ("estado", "arreglo", "fecha_entrega")
    list_editable = ("estado",)
    search_fields = ("nombre", "correo", "telefono")
