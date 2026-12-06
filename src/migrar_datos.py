"""Migra los productos de la base SQLite a PostgreSQL.

Copia todos los registros conservando sus ids, en una sola transacción,
y ajusta la secuencia del id para que los productos nuevos continúen
desde el último id migrado.

La ruta del archivo SQLite se toma de la variable SQLITE_PATH
(por defecto "productos.db").
"""

import os
import sqlite3
import sys

from database import conectar, crear_tabla

SQLITE_PATH = os.environ.get("SQLITE_PATH", "productos.db")


def leer_productos_sqlite(ruta):
    """Devuelve todos los productos de la base SQLite ordenados por id."""
    conexion = sqlite3.connect(f"file:{ruta}?mode=ro", uri=True)
    try:
        cursor = conexion.execute(
            "SELECT id, nombre, precio, cantidad FROM productos ORDER BY id"
        )
        return cursor.fetchall()
    finally:
        conexion.close()


def migrar():
    if not os.path.isfile(SQLITE_PATH):
        print(f"No se encontró el archivo SQLite: {SQLITE_PATH}")
        sys.exit(1)

    productos = leer_productos_sqlite(SQLITE_PATH)
    print(f"Registros encontrados en SQLite: {len(productos)}")

    crear_tabla()

    # El bloque "with" confirma la transacción al terminar o la revierte
    # completa si ocurre cualquier error.
    with conectar() as conexion:
        with conexion.cursor() as cursor:
            cursor.execute("SELECT COUNT(*) FROM productos")
            if cursor.fetchone()[0] > 0:
                print("La tabla productos en PostgreSQL ya tiene datos. "
                      "Migración cancelada para no duplicar registros.")
                sys.exit(1)

            cursor.executemany(
                "INSERT INTO productos (id, nombre, precio, cantidad) "
                "VALUES (%s, %s, %s, %s)",
                productos,
            )

            # Ajusta la secuencia del id al último id migrado.
            cursor.execute(
                """
                SELECT setval(
                    pg_get_serial_sequence('productos', 'id'),
                    COALESCE((SELECT MAX(id) FROM productos), 1),
                    (SELECT COUNT(*) FROM productos) > 0
                )
                """
            )

            cursor.execute("SELECT COUNT(*) FROM productos")
            total = cursor.fetchone()[0]

    print(f"Registros migrados a PostgreSQL: {total}")


if __name__ == "__main__":
    migrar()
