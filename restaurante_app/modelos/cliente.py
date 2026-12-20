"""Modelo que representa a un cliente que realiza pedidos en el restaurante."""


class Cliente:
    def __init__(self, nombre: str, mesa: int):
        # Datos de identificación y lista de productos solicitados
        self.nombre = nombre
        self.mesa = mesa
        self.pedidos: list[str] = []

    def agregar_pedido(self, nombre_producto: str) -> None:
        """Agrega un producto al historial del cliente."""
        self.pedidos.append(nombre_producto)

    def __str__(self) -> str:
        detalle_pedidos = ", ".join(self.pedidos) if self.pedidos else "Sin pedidos"
        return f"Cliente: {self.nombre} | Mesa: {self.mesa} | Pedidos: {detalle_pedidos}"
    