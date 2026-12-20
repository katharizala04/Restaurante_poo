"""Servicio que coordina productos, clientes y pedidos del restaurante."""

from modelos.cliente import Cliente
from modelos.producto import Producto


class Restaurante:
    def __init__(self, nombre: str):
        self.nombre = nombre
        self.productos: list[Producto] = []
        self.clientes: list[Cliente] = []

    def registrar_producto(self, producto: Producto) -> None:
        """Registra un objeto Producto en el catálogo."""
        self.productos.append(producto)

    def registrar_cliente(self, cliente: Cliente) -> None:
        """Registra un objeto Cliente en el sistema."""
        self.clientes.append(cliente)

    def asignar_pedido(self, nombre_cliente: str, nombre_producto: str) -> bool:
        """Asigna un producto disponible a un cliente registrado."""
        cliente = self._buscar_cliente(nombre_cliente)
        producto = self._buscar_producto(nombre_producto)

        if cliente is None or producto is None or not producto.disponible:
            return False

        cliente.agregar_pedido(producto.nombre)
        return True

    def _buscar_cliente(self, nombre: str) -> Cliente | None:
        for cliente in self.clientes:
            if cliente.nombre.lower() == nombre.lower():
                return cliente
        return None

    def _buscar_producto(self, nombre: str) -> Producto | None:
        for producto in self.productos:
            if producto.nombre.lower() == nombre.lower():
                return producto
        return None

    def mostrar_resumen(self) -> None:
        """Muestra en consola los productos y clientes registrados."""
        print(f"=== {self.nombre} ===")
        print("\nProductos:")
        for producto in self.productos:
            print(f"  - {producto}")

        print("\nClientes:")
        for cliente in self.clientes:
            print(f"  - {cliente}")