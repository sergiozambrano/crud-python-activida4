"""Conexión a la base de datos SQLite y creación de la tabla productos."""

import sqlite3

DB_NAME = "productos.db"


def conectar():
    """Devuelve una conexión a la base de datos SQLite."""
    return sqlite3.connect(DB_NAME)


def crear_tabla():
    """Crea la tabla productos si no existe."""
    with conectar() as conexion:
        conexion.execute(
            """
            CREATE TABLE IF NOT EXISTS productos (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nombre TEXT NOT NULL,
                precio REAL NOT NULL,
                cantidad INTEGER NOT NULL
            )
            """
        )
    conexion.close()
