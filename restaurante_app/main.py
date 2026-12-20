"""Punto de entrada para ejecutar y probar el sistema modular del restaurante."""

from modelos.cliente import Cliente
from modelos.producto import Producto
from servicios.restaurante import Restaurante


def main() -> None:
    restaurante = Restaurante("Rincon Esmeraldeño")

    # Registro de productos
    plato = Producto("Tapao Arrecho", "Plato fuerte", 9.50)
    bebida = Producto("jugo de mora", "Bebida", 2.00)
    postre = Producto("Cheese cake frutos rojos", "Postre", 2.00, disponible=False)

    restaurante.registrar_producto(plato)
    restaurante.registrar_producto(bebida)
    restaurante.registrar_producto(postre)

    # Registro de clientes
    cliente_1 = Cliente("Eder Flores", mesa=1)
    cliente_2 = Cliente("Amie Flores", mesa=2)

    restaurante.registrar_cliente(cliente_1)
    restaurante.registrar_cliente(cliente_2)

    # Asignación de pedidos
    restaurante.asignar_pedido("Eder Flores", "Tapao Arrecho")
    restaurante.asignar_pedido("Eder Flores", "jugo de mora")
    restaurante.asignar_pedido("Amie Flores", "Cheese cake frutos rojos")  # No se asigna por estar agotado

    # Salida organizada en consola
    restaurante.mostrar_resumen()


if __name__ == "__main__":
    main()