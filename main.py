"""Punto de entrada del CRUD de productos."""

import sqlite3

from crud import (
    actualizar_producto,
    crear_producto,
    obtener_producto,
    listar_productos,
    eliminar_producto,
)
from database import crear_tabla


def pedir_texto(mensaje):
    """Pide un texto no vacío al usuario."""
    while True:
        valor = input(mensaje).strip()
        if valor:
            return valor
        print("El valor no puede estar vacío.")


def pedir_float_positivo(mensaje):
    """Pide un número decimal mayor que cero."""
    while True:
        try:
            valor = float(input(mensaje))
            if valor > 0:
                return valor
        except ValueError:
            pass
        print("Debe ingresar un número mayor que cero.")


def pedir_int_positivo(mensaje):
    """Pide un número entero mayor que cero."""
    while True:
        try:
            valor = int(input(mensaje))
            if valor > 0:
                return valor
        except ValueError:
            pass
        print("Debe ingresar un número entero mayor que cero.")


def opcion_insertar():
    print("\n--- Insertar producto ---")
    nombre = pedir_texto("Nombre: ")
    precio = pedir_float_positivo("Precio: ")
    cantidad = pedir_int_positivo("Cantidad: ")
    try:
        nuevo_id = crear_producto(nombre, precio, cantidad)
        print(f"Producto registrado correctamente con id {nuevo_id}.")
    except (ValueError, sqlite3.Error) as error:
        print(f"Error al registrar el producto: {error}")


def opcion_actualizar():
    print("\n--- Actualizar producto ---")
    id_producto = pedir_int_positivo("Id del producto a actualizar: ")
    producto = obtener_producto(id_producto)
    if producto is None:
        print(f"No existe un producto con id {id_producto}.")
        return

    _, nombre, precio, cantidad = producto
    print(f"Datos actuales -> Nombre: {nombre} | Precio: {precio} | Cantidad: {cantidad}")
    nuevo_nombre = pedir_texto("Nuevo nombre: ")
    nuevo_precio = pedir_float_positivo("Nuevo precio: ")
    nueva_cantidad = pedir_int_positivo("Nueva cantidad: ")
    try:
        if actualizar_producto(id_producto, nuevo_nombre, nuevo_precio, nueva_cantidad):
            print("Producto actualizado correctamente.")
        else:
            print(f"No existe un producto con id {id_producto}.")
    except (ValueError, sqlite3.Error) as error:
        print(f"Error al actualizar el producto: {error}")


def opcion_listar():
    print("\n--- Listado de productos ---")

    productos = listar_productos()

    if not productos:
        print("No hay productos registrados.")
        return

    print("-" * 65)
    print(f"{'ID':<8}{'NOMBRE':<25}{'PRECIO':<15}{'CANTIDAD':<10}")
    print("-" * 65)

    for producto in productos:
        id_producto, nombre, precio, cantidad = producto
        print(
            f"{id_producto:<8}{nombre:<25}"
            f"{precio:<15.2f}{cantidad:<10}"
        )

    print("-" * 65)


def opcion_eliminar():
    print("\n--- Eliminar producto ---")

    id_producto = pedir_int_positivo(
        "Ingrese el ID del producto que desea eliminar: "
    )

    producto = obtener_producto(id_producto)

    if producto is None:
        print(f"No existe un producto con ID {id_producto}.")
        return

    _, nombre, precio, cantidad = producto

    print(f"Producto: {nombre}")
    print(f"Precio: {precio}")
    print(f"Cantidad: {cantidad}")

    confirmacion = input(
        "¿Está seguro de eliminar este producto? (s/n): "
    ).strip().lower()

    if confirmacion == "s":
        if eliminar_producto(id_producto):
            print("Producto eliminado correctamente.")
        else:
            print("No fue posible eliminar el producto.")
    else:
        print("Eliminación cancelada.")




def mostrar_menu():
    print("\n===== CRUD DE PRODUCTOS =====")
    print("1. Insertar producto")
    print("2. Actualizar producto")
    print("3. Listar productos")
    print("4. Eliminar producto")
    print("0. Salir")


def main():
    crear_tabla()
    opciones = {
    "1": opcion_insertar,
    "2": opcion_actualizar,
    "3": opcion_listar,
    "4": opcion_eliminar,
}

    while True:
        mostrar_menu()
        opcion = input("Seleccione una opción: ").strip()
        if opcion == "0":
            print("¡Hasta luego!")
            break
        accion = opciones.get(opcion)
        if accion:
            accion()
        else:
            print("Opción no válida.")


if __name__ == "__main__":
    main()


def opcion_listar():
    print("\n--- Listado de productos ---")

    productos = listar_productos()

    if not productos:
        print("No hay productos registrados.")
        return

    print("-" * 65)
    print(f"{'ID':<8}{'NOMBRE':<25}{'PRECIO':<15}{'CANTIDAD':<10}")
    print("-" * 65)

    for producto in productos:
        id_producto, nombre, precio, cantidad = producto
        print(
            f"{id_producto:<8}{nombre:<25}"
            f"{precio:<15.2f}{cantidad:<10}"
        )

    print("-" * 65)

