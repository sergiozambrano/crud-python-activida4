"""Punto de entrada del CRUD de productos."""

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


def mostrar_menu():
    print("\n===== CRUD DE PRODUCTOS =====")
    print("0. Salir")


def main():
    crear_tabla()
    opciones = {}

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
