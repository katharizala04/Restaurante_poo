# Sistema Básico de Gestión de Restaurante (POO Modular)

**Estudiante:** Katherine Arizala  
**Asignatura:** Programación Orientada a Objetos — Semana 4

## Descripción del sistema
Proyecto modular en Python que modela el funcionamiento básico de un restaurante aplicando Programación Orientada a Objetos. Utiliza clases, constructores `__init__()`, atributos, métodos, representación legible con `__str__()` y separación de responsabilidades entre entidades, lógica de coordinación y punto de entrada.

## Estructura del proyecto
restaurante_app/modelos/producto.py: Define la clase "Producto" (nombre, categoría, precio, disponibilidad y método `__str__()`).
restaurante_app/modelos/cliente.py: Define la clase "Cliente" (nombre, mesa, historial de pedidos y método `__str__()`).
restaurante_app/servicios/restaurante.py`: Define la clase "Restaurante" para registrar productos y clientes, validar disponibilidad y asignar pedidos.
restaurante_app/main.py: Coordina la creación de objetos, ejecuta el flujo de prueba y muestra el resumen en consola.
README.md`: Documentación general del repositorio.

## Ejecución local
Desde la carpeta "restaurante_app":

```bash
python main.py
