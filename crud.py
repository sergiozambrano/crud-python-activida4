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
