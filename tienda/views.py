from django.contrib import messages
from django.shortcuts import redirect, render

from .forms import PedidoForm


def inicio(request):
    if request.method == "POST":
        form = PedidoForm(request.POST)
        if form.is_valid():
            pedido = form.save()
            messages.success(
                request,
                f"Gracias, {pedido.nombre}. Tu pedido fue registrado para el {pedido.fecha_entrega:%d/%m/%Y}.",
            )
            return redirect("/#pedido")
    else:
        form = PedidoForm()
    return render(request, "tienda/index.html", {"form": form})
