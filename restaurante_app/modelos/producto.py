"""Modelo que representa un plato, bebida o producto del restaurante."""


class Producto:
    def __init__(self, nombre: str, categoria: str, precio: float, disponible: bool = True):
        # Atributos básicos del producto
        self.nombre = nombre
        self.categoria = categoria
        self.precio = precio
        self.disponible = disponible

    def cambiar_disponibilidad(self, disponible: bool) -> None:
        """Actualiza si el producto está disponible para servir."""
        self.disponible = disponible

    def __str__(self) -> str:
        estado = "Disponible" if self.disponible else "Agotado"
        return f"{self.nombre} ({self.categoria}) - ${self.precio:.2f} [{estado}]"