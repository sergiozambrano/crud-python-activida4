"""Operaciones CRUD sobre la tabla productos."""

from database import conectar


def obtener_producto(id_producto):
    """Devuelve el producto con el id indicado, o None si no existe."""
    conexion = conectar()
    try:
        cursor = conexion.execute(
            "SELECT id, nombre, precio, cantidad FROM productos WHERE id = %s",
            (id_producto,),
        )
        return cursor.fetchone()
    finally:
        conexion.close()


def listar_productos():
    """Devuelve todos los productos registrados en la base de datos."""
    conexion = conectar()
    try:
        cursor = conexion.execute(
            "SELECT id, nombre, precio, cantidad FROM productos ORDER BY id"
        )
        return cursor.fetchall()
    finally:
        conexion.close()


def validar_datos(nombre, precio, cantidad):
    """Valida los datos de un producto y devuelve el nombre sin espacios.

    Lanza ValueError si algún dato no es válido.
    """
    nombre = (nombre or "").strip()
    if not nombre:
        raise ValueError("El nombre no puede estar vacío.")
    if precio <= 0:
        raise ValueError("El precio debe ser un número positivo.")
    if cantidad <= 0:
        raise ValueError("La cantidad debe ser un número positivo.")
    return nombre


def crear_producto(nombre, precio, cantidad):
    """Inserta un nuevo producto y devuelve su id.

    Lanza ValueError si los datos no son válidos.
    """
    nombre = validar_datos(nombre, precio, cantidad)

    conexion = conectar()
    try:
        cursor = conexion.execute(
            "INSERT INTO productos (nombre, precio, cantidad) VALUES (%s, %s, %s) RETURNING id",
            (nombre, precio, cantidad),
        )
        nuevo_id = cursor.fetchone()[0]
        conexion.commit()
        return nuevo_id
    finally:
        conexion.close()


def actualizar_producto(id_producto, nombre, precio, cantidad):
    """Actualiza un producto existente.

    Devuelve True si se actualizó y False si el id no existe.
    Lanza ValueError si los datos no son válidos.
    """
    nombre = validar_datos(nombre, precio, cantidad)
    if obtener_producto(id_producto) is None:
        return False

    conexion = conectar()
    try:
        conexion.execute(
            "UPDATE productos SET nombre = %s, precio = %s, cantidad = %s WHERE id = %s",
            (nombre, precio, cantidad, id_producto),
        )
        conexion.commit()
        return True
    finally:
        conexion.close()


def eliminar_producto(id_producto):
    """Elimina un producto por su identificador.

    Devuelve True si se eliminó y False si no existe.
    """
    conexion = conectar()
    try:
        cursor = conexion.execute(
            "DELETE FROM productos WHERE id = %s",
            (id_producto,),
        )
        conexion.commit()
        return cursor.rowcount > 0
    finally:
        conexion.close()
