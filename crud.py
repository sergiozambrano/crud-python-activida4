"""Operaciones CRUD sobre la tabla productos."""

from database import conectar


def obtener_producto(id_producto):
    """Devuelve el producto con el id indicado, o None si no existe."""
    conexion = conectar()
    try:
        cursor = conexion.execute(
            "SELECT id, nombre, precio, cantidad FROM productos WHERE id = ?",
            (id_producto,),
        )
        return cursor.fetchone()
    finally:
        conexion.close()


def crear_producto(nombre, precio, cantidad):
    """Inserta un nuevo producto y devuelve su id.

    Lanza ValueError si los datos no son válidos.
    """
    nombre = (nombre or "").strip()
    if not nombre:
        raise ValueError("El nombre no puede estar vacío.")
    if precio <= 0:
        raise ValueError("El precio debe ser un número positivo.")
    if cantidad <= 0:
        raise ValueError("La cantidad debe ser un número positivo.")

    conexion = conectar()
    try:
        cursor = conexion.execute(
            "INSERT INTO productos (nombre, precio, cantidad) VALUES (?, ?, ?)",
            (nombre, precio, cantidad),
        )
        conexion.commit()
        return cursor.lastrowid
    finally:
        conexion.close()
