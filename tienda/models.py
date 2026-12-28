from django.core.validators import MaxValueValidator, MinValueValidator, RegexValidator
from django.db import models


class Pedido(models.Model):
    """Pedido personalizado de un cliente de la floristería."""

    ARREGLOS = [
        ("rosas", "Ramo de rosas"),
        ("girasoles", "Ramo de girasoles"),
        ("tulipanes", "Tulipanes surtidos"),
        ("orquidea", "Orquídea en maceta"),
    ]
    PAGOS = [
        ("efectivo", "Efectivo contra entrega"),
        ("transferencia", "Transferencia bancaria"),
    ]
    ESTADOS = [
        ("pendiente", "Pendiente"),
        ("preparacion", "En preparación"),
        ("entregado", "Entregado"),
    ]

    nombre = models.CharField(
        "nombre completo",
        max_length=80,
        validators=[RegexValidator(r"^[A-Za-zÁÉÍÓÚáéíóúÑñ ]{5,80}$", "Solo letras y espacios (mínimo 5).")],
    )
    correo = models.EmailField("correo electrónico")
    telefono = models.CharField(
        "celular",
        max_length=10,
        validators=[RegexValidator(r"^09[0-9]{8}$", "Celular de 10 dígitos que empieza con 09.")],
    )
    arreglo = models.CharField("arreglo", max_length=20, choices=ARREGLOS)
    cantidad = models.PositiveSmallIntegerField(
        "cantidad",
        validators=[MinValueValidator(1), MaxValueValidator(20)]
    )
    fecha_entrega = models.DateField("fecha de entrega")
    direccion = models.CharField("dirección de entrega", max_length=120)
    mensaje = models.CharField("mensaje para la tarjeta", max_length=150, blank=True)
    pago = models.CharField("forma de pago", max_length=20, choices=PAGOS)
    estado = models.CharField("estado", max_length=20, choices=ESTADOS, default="pendiente")
    creado = models.DateTimeField("registrado el", auto_now_add=True)

    class Meta:
        ordering = ["fecha_entrega"]

    def __str__(self):
        return f"{self.nombre} - {self.get_arreglo_display()} ({self.fecha_entrega})"
