# 2.1. Página con Base de Datos — CRUD con Flask y PostgreSQL

> Aplicación web desarrollada con **Flask** y **PostgreSQL (`psycopg2`)** que demuestra cómo conectar un servidor Python a una base de datos relacional para realizar operaciones **CRUD** (*Create, Read, Update, Delete*) sobre una tabla de usuarios mediante formularios HTML y plantillas **Jinja2**.

---

## ¿Qué hace este proyecto?

Esta práctica conecta una aplicación Flask con una base de datos **PostgreSQL** (`registros`) y ofrece dos vistas principales:

1. **Consulta de usuarios (`/`):** obtiene todos los registros de la tabla `usuarios` y los renderiza dinámicamente en una tabla HTML.
2. **Gestión CRUD (`/formulario`):** permite seleccionar una operación (`create`, `update` o `delete`) desde un formulario HTML, ejecutar la consulta SQL parametrizada correspondiente en PostgreSQL, confirmar los cambios con `commit()` y redirigir de vuelta a la vista principal.

---

## Arquitectura y cómo está hecho

El proyecto sigue una **arquitectura monolítica ligera en capas** separando la lógica de conexión a datos, el enrutamiento/controlador y la presentación:

```text
[Navegador]
   │  GET /  |  GET/POST /formulario
   ▼
[app.py]  ──(Controlador Flask + match-case CRUD)──▶ [templates/*.html] (Jinja2)
   │
   │  get_conn()
   ▼
[connect.py] ──(psycopg2.connect)──▶ [PostgreSQL: registros.usuarios]
```

### Decisiones de diseño destacadas
- **Separación de la conexión:** la creación de la conexión `psycopg2` se aísla en [`connect.py`](./connect.py) mediante la función `get_conn()`, evitando duplicar credenciales dentro de las rutas.
- **Consultas parametrizadas:** todas las sentencias `INSERT`, `UPDATE` y `DELETE` en [`app.py`](./app.py) usan placeholders `%s` para prevenir inyección SQL.
- **Despacho con `match-case`:** las operaciones del formulario (`create`, `delete`, `update`) se despachan con la estructura `match-case` (disponible desde Python 3.10+).
- **Esquema reproducible:** [`schema.sql`](./schema.sql) define la tabla `usuarios` e inserta cuatro registros iniciales de prueba.

---

## Estructura del código

```text
2.1.Pagina-base-de-datos/
├── app.py                        # Servidor Flask y rutas CRUD ("/" y "/formulario")
├── connect.py                    # Función get_conn() para conectar a PostgreSQL con psycopg2
├── schema.sql                    # Script DDL/DML para crear y poblar la tabla usuarios
├── static/                       # Carpeta reservada para archivos estáticos (CSS/JS/imágenes)
├── templates/
│   ├── mostrarDatos.html         # Vista tabular de los registros consultados en "/"
│   └── formulario.html           # Formulario HTML para operaciones Create, Update y Delete
└── README.md                     # Documentación de la práctica
```

### Detalle de archivos

| Archivo | Rol en la arquitectura | Descripción |
| :--- | :--- | :--- |
| [`app.py`](./app.py) | Punto de entrada / Controlador | Instancia la app Flask, define `/` y `/formulario`, ejecuta consultas SQL y gestiona redirecciones. |
| [`connect.py`](./connect.py) | Capa de conexión a datos | Exporta `get_conn()`, que devuelve una conexión `psycopg2` hacia PostgreSQL (`localhost`, BD `registros`). |
| [`schema.sql`](./schema.sql) | Esquema de base de datos | Crea la tabla `usuarios` (`id`, `nombre`, `email`, `password`, `creado_en`) e inserta 4 usuarios de ejemplo. |
| [`templates/mostrarDatos.html`](./templates/mostrarDatos.html) | Vista (Read) | Itera sobre la variable `registros` con Jinja2 para construir una tabla HTML con ID, Nombre y Email. |
| [`templates/formulario.html`](./templates/formulario.html) | Vista (Create/Update/Delete) | Formulario `POST` hacia `/formulario` con selector de operación (`opciones`) y campos `nombre`, `email` y `password`. |

---

## Rutas definidas en [`app.py`](./app.py)

| Ruta | Métodos HTTP | Plantilla / Respuesta | Descripción |
| :--- | :--- | :--- | :--- |
| `/` | `GET` | [`mostrarDatos.html`](./templates/mostrarDatos.html) | Ejecuta `SELECT * FROM Usuarios`, cierra la conexión y muestra todos los registros en una tabla. |
| `/formulario` | `GET` | [`formulario.html`](./templates/formulario.html) | Renderiza el formulario para crear, actualizar o eliminar usuarios. |
| `/formulario` | `POST` | Redirección a `/` | Lee `opciones`, `nombre`, `email` y `password`, ejecuta `INSERT`, `UPDATE` o `DELETE`, aplica `commit()` y redirige a `/`. |

---

## Requisitos

- **Python 3.10 o superior** (requerido por el uso de `match-case`).
- **PostgreSQL** instalado y en ejecución en `localhost`.
- Dependencias de Python:
  - `flask`
  - `psycopg2` (o `psycopg2-binary`)

---

## Método de ejecución

1. Crea la base de datos `registros` en PostgreSQL y ejecuta [`schema.sql`](./schema.sql):

   ```bash
   psql -U postgres -c "CREATE DATABASE registros;"
   psql -U postgres -d registros -f schema.sql
   ```

2. Verifica que las credenciales en [`connect.py`](./connect.py) (`host`, `user`, `password`, `dbname`) coincidan con tu instancia local de PostgreSQL.

3. Ubícate en la carpeta del proyecto e instala las dependencias (se recomienda usar un entorno virtual):

   ```bash
   cd 2.1.Pagina-base-de-datos
   python -m venv venv
   # Windows (PowerShell): .\venv\Scripts\Activate.ps1
   # macOS / Linux:        source venv/bin/activate
   pip install flask psycopg2-binary
   ```

4. Ejecuta la aplicación:

   ```bash
   python app.py
   ```

5. Abre en tu navegador:
   - Listado de usuarios: `http://127.0.0.1:5000/`
   - Formulario CRUD: `http://127.0.0.1:5000/formulario`

---

## Propuestas de práctica (retos sugeridos)

Para reforzar el manejo de Flask con PostgreSQL, intenta implementar estas mejoras pequeñas:

1. **Navegación directa entre vistas:** agrega un botón o enlace en `mostrarDatos.html` para ir al formulario CRUD y otro en `formulario.html` para regresar al listado de usuarios.
2. **Mostrar fecha de registro y filtro de búsqueda:** incluye la columna `creado_en` en la tabla principal y añade un buscador simple por nombre o correo para filtrar los registros mostrados.
3. **Validaciones y control de errores:** evita ejecutar consultas si algún campo llega vacío y muestra un mensaje claro al usuario cuando intente insertar un correo repetido (restricción `UNIQUE`) o actualizar/eliminar un registro que no exista.
4. **Hoja de estilos en `static/`:** aprovecha la carpeta `static/` para crear un archivo CSS que dé formato limpio a la tabla de usuarios y al formulario CRUD.

---

> [← Volver al índice del repositorio](../README.md)
