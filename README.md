# crud-python-activida4

CRUD de consola en Python para gestionar productos (id, nombre, precio, cantidad) guardados en una base de datos PostgreSQL 18. Todo corre en contenedores Docker orquestados con Docker Compose.

## Requisitos

- Docker y Docker Compose
- (Opcional, solo para ejecutar sin Docker) Python 3.12 y las dependencias de `requirements.txt`

## Estructura

```
├── src/
│   ├── main.py            # Menú de consola (punto de entrada)
│   ├── database.py        # Conexión a PostgreSQL y creación de la tabla
│   ├── crud.py            # Operaciones CRUD
│   └── migrar_datos.py    # Script de migración de SQLite a PostgreSQL
├── .env.example           # Plantilla de variables de conexión
├── .gitignore
├── compose.yml            # Servicios db (PostgreSQL) y app (CRUD)
├── Dockerfile             # Imagen de la aplicación
├── requirements.txt       # Dependencias (psycopg)
└── README.md
```

## Configuración

Copie la plantilla de variables y cambie la contraseña:

```bash
cp .env.example .env
```

El archivo `.env` contiene las credenciales y no se sube al repositorio.

## Ejecución

```bash
# 1. Levantar la base de datos (esperar a que esté "healthy")
docker compose up -d db
docker compose ps

# 2. Usar el CRUD
docker compose run --rm app
```

La tabla `productos` se crea automáticamente la primera vez. Los datos se guardan en el volumen `pgdata`, así que se conservan después de `docker compose down`. Para borrarlos también, use `docker compose down -v`.

## Migración desde SQLite

Si tiene datos de la versión anterior en `productos.db`, cópielos a PostgreSQL con:

```bash
docker compose run --rm -v ./productos.db:/app/productos.db:ro app python migrar_datos.py
```

El script copia todos los registros conservando sus ids en una sola transacción y ajusta la secuencia del `id`. Si la tabla de PostgreSQL ya tiene datos, no hace nada para no duplicar registros.

Para revisar los datos con `psql`:

```bash
docker compose exec db psql -U <DB_USER> -d <DB_NAME> -c "SELECT * FROM productos ORDER BY id"
```

## Funcionalidades

- [x] Estructura del proyecto y conexión a la base de datos
- [x] Insertar productos
- [x] Actualizar productos
- [x] Eliminar productos
- [x] Listar productos
- [x] Migración a PostgreSQL con Docker
