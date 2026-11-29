# crud-python-activida4

CRUD de consola en Python para gestionar productos (id, nombre, precio, cantidad) guardados en una base de datos SQLite.

## Requisitos

- Python 3.8 o superior
- No necesita dependencias externas (usa `sqlite3` de la librería estándar)

## Estructura

```
├── main.py       # Menú de consola (punto de entrada)
├── database.py   # Conexión a SQLite y creación de la tabla productos
└── crud.py       # Operaciones CRUD
```

## Ejecución

```bash
python main.py
```

La primera vez se crea el archivo `productos.db` con la tabla `productos`.

## Funcionalidades

- [x] Estructura del proyecto y conexión a la base de datos
- [x] Insertar productos
- [ ] Actualizar productos
- [ ] Eliminar productos
- [ ] Listar productos
