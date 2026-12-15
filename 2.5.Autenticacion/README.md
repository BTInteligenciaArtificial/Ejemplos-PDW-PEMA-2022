# 2.5. Autenticación — Login, Registro y Rutas Protegidas con Flask-Login

> Aplicación web completa con **Flask**, **PostgreSQL (`psycopg2`)**, **Flask-Login** y **Werkzeug Security** construida sobre el patrón **Application Factory** y **Blueprints**. Implementa registro de usuarios con contraseñas hasheadas, inicio y cierre de sesión basados en cookies, gestión del ciclo de vida de la conexión a BD con `g` y protección de rutas mediante `@login_required`.

---

## ¿Qué hace este proyecto?

Esta práctica integra todos los fundamentos de la Etapa 2 en un sistema de autenticación funcional conectado a PostgreSQL (`Inventario`):

1. **Registro de usuarios (`/auth/register`):** valida que el nombre de usuario no exista, hashea la contraseña con `generate_password_hash()` (Werkzeug) y guarda el usuario en la tabla `Users`.
2. **Inicio de sesión (`/auth/login`):** busca al usuario en PostgreSQL, verifica su contraseña contra el hash almacenado con `check_password_hash()` y crea la sesión con `login_user()`.
3. **Cierre de sesión (`/auth/logout`):** destruye la sesión activa con `logout_user()` y redirige al login.
4. **Rutas protegidas (`/products/`):** utiliza el decorador `@login_required` para restringir el acceso únicamente a usuarios autenticados; si el usuario no ha iniciado sesión, `Flask-Login` lo redirige automáticamente a `auth.login`. Una vez autenticado, consulta hasta 5 productos de la tabla `Products` y los muestra en tarjetas.

---

## Arquitectura y cómo está hecho

El proyecto utiliza una **arquitectura modular en capas** con **Application Factory**, **extensiones desacopladas** y **ciclo de vida de conexión por petición**:

```text
[.env] ──▶ [config.py] ──▶ [run.py] ──▶ [app/__init__.py] (create_app)
                                              │
          ┌───────────────────────────────────┼───────────────────────────────────┐
          ▼                                   ▼                                   ▼
   [app/extensions.py]                   [app/db.py]                       Blueprints
   (LoginManager +                    (get_conn() en `g`               ├── [auth.py] (/auth)
    user_loader +                      + close_db() en                 │     ├── login.html
    login_view)                        teardown_appcontext)            │     └── register.html
          │                                   │                        └── [products.py] (/products)
          ▼                                   ▼                              └── indexProducts.html
   [app/models.py]                 [PostgreSQL: Inventario]
   (User(UserMixin))               (Tablas Users y Products)
```

### Decisiones de diseño destacadas
- **Extensiones desacopladas ([`app/extensions.py`](./app/extensions.py)):** `login_manager` se instancia sin asociarse a una app específica y se enlaza dentro de `create_app()` mediante `login_manager.init_app(app)`, evitando importaciones circulares.
- **Conexión por contexto de aplicación ([`app/db.py`](./app/db.py)):** `get_conn()` reutiliza una única conexión PostgreSQL por petición guardándola en `flask.g`, y `app.teardown_appcontext(close_db)` garantiza su cierre automático al terminar cada petición.
- **Modelo compatible con Flask-Login ([`app/models.py`](./app/models.py)):** la clase `User` hereda de `UserMixin` para proveer `is_authenticated`, `is_active`, `is_anonymous` y `get_id()`.
- **Seguridad en contraseñas:** nunca se almacenan contraseñas en texto plano; se utiliza `generate_password_hash` y `check_password_hash` de `werkzeug.security`.
- **Reconstrucción de sesión (`user_loader`):** el decorador `@login_manager.user_loader` en [`app/__init__.py`](./app/__init__.py) recarga el objeto `User` desde PostgreSQL en cada petición autenticada usando el ID almacenado en la cookie de sesión.

---

## Estructura del código

```text
2.5.Autenticacion/
├── .env                                    # Variables de entorno locales (no versionar en Git)
├── config.py                               # Carga .env y define la clase Config
├── run.py                                  # Punto de entrada: invoca create_app(Config)
├── schema.sql                              # Script SQL para crear las tablas Products y Users
├── app/
│   ├── __init__.py                         # Factory create_app(): config, blueprints, teardown y Flask-Login
│   ├── db.py                               # Gestión de conexión PostgreSQL en flask.g (get_conn / close_db)
│   ├── extensions.py                       # Instancia global desacoplada de LoginManager
│   ├── models.py                           # Modelo User(UserMixin)
│   ├── blueprints/
│   │   ├── auth.py                         # Blueprint "auth": /auth/, /auth/login, /auth/register, /auth/logout
│   │   └── products.py                     # Blueprint "products": /products/ protegida con @login_required
│   ├── static/                             # Carpeta para archivos estáticos
│   └── templates/
│       ├── auth/
│       │   ├── login.html                  # Formulario de inicio de sesión
│       │   └── register.html               # Formulario de registro de usuario
│       └── products/
│           └── indexProducts.html          # Listado de productos para usuarios autenticados
└── README.md                               # Documentación de la práctica
```

### Detalle de archivos

| Archivo | Rol en la arquitectura | Descripción |
| :--- | :--- | :--- |
| [`run.py`](./run.py) | Punto de entrada | Crea la app con `create_app(Config)` y ejecuta el servidor Flask. |
| [`config.py`](./config.py) | Configuración | Carga `.env` con `python-dotenv` y expone `DEBUG`, `DB_HOST`, `DB_USER`, `DB_PASSWORD` y `DB_NAME`. |
| [`schema.sql`](./schema.sql) | Esquema SQL | Crea las tablas `Products` (`product_id`, `product_name`, `product_price`) y `Users` (`user_id`, `username`, `password`). |
| [`app/__init__.py`](./app/__init__.py) | Application Factory | Configura la app, registra `products_bp` y `auth_bp`, enlaza `close_db`, inicializa `login_manager` y define `load_user`. |
| [`app/db.py`](./app/db.py) | Capa de acceso a datos | Implementa `get_conn()` (guarda la conexión `psycopg2` en `g.db`) y `close_db(e=None)` para liberarla al cerrar el contexto. |
| [`app/extensions.py`](./app/extensions.py) | Extensiones | Instancia `login_manager = LoginManager()` para su inicialización diferida. |
| [`app/models.py`](./app/models.py) | Modelo de dominio | Define `User(UserMixin)` con atributos `id`, `username` y `password`. |
| [`app/blueprints/auth.py`](./app/blueprints/auth.py) | Blueprint de autenticación | Gestiona login, registro con hash de contraseña, mensajes `flash` y cierre de sesión. |
| [`app/blueprints/products.py`](./app/blueprints/products.py) | Blueprint protegido | Ruta `/products/` decorada con `@login_required` que consulta `SELECT * FROM Products LIMIT 5`. |
| [`app/templates/auth/login.html`](./app/templates/auth/login.html) | Vista HTML | Formulario `POST` hacia `/auth/login` con campos `username` y `password`. |
| [`app/templates/auth/register.html`](./app/templates/auth/register.html) | Vista HTML | Formulario `POST` hacia `/auth/register` con campos `username` y `password`. |
| [`app/templates/products/indexProducts.html`](./app/templates/products/indexProducts.html) | Vista HTML | Renderiza los productos consultados en tarjetas flexibles (`product[1]` nombre y `product[2]` precio). |

---

## Rutas definidas

| Ruta completa | Blueprint | Métodos HTTP | Acceso | Descripción |
| :--- | :--- | :--- | :--- | :--- |
| `/` | App principal ([`app/__init__.py`](./app/__init__.py)) | `GET` | Público | Devuelve `<h1>Index</h1>`. |
| `/auth/` | `auth_bp` ([`auth.py`](./app/blueprints/auth.py)) | `GET` | Público | Redirige automáticamente a `/auth/login`. |
| `/auth/login` | `auth_bp` ([`auth.py`](./app/blueprints/auth.py)) | `GET`, `POST` | Público | Muestra el login o autentica al usuario y redirige a `/products`. |
| `/auth/register` | `auth_bp` ([`auth.py`](./app/blueprints/auth.py)) | `GET`, `POST` | Público | Muestra el registro o inserta el nuevo usuario con contraseña hasheada. |
| `/auth/logout` | `auth_bp` ([`auth.py`](./app/blueprints/auth.py)) | `GET` | Sesión activa | Cierra la sesión actual y redirige a `/auth/login`. |
| `/products/` | `products_bp` ([`products.py`](./app/blueprints/products.py)) | `GET` | **Protegida (`@login_required`)** | Consulta hasta 5 productos de PostgreSQL y renderiza `indexProducts.html`. |

---

## Variables de entorno esperadas (`.env`)

```env
FLASK_DEBUG=True
DB_HOST=localhost
DB_USER=postgres
DB_PASSWORD=1234
DB_NAME=Inventario
```

> **Nota técnica sobre `SECRET_KEY`:** Flask requiere una clave secreta (`SECRET_KEY`) para firmar las cookies de sesión de **Flask-Login** y los mensajes `flash()`. Si al iniciar sesión o registrar un usuario Flask lanza un error indicando que falta `SECRET_KEY`, agrega `SECRET_KEY=tu_clave_secreta` en `.env` y `SECRET_KEY = os.getenv("SECRET_KEY")` en [`config.py`](./config.py).

---

## Requisitos

- **Python 3.9 o superior**
- **PostgreSQL** con la base de datos `Inventario` creada a partir de [`schema.sql`](./schema.sql).
- Dependencias de Python:
  - `flask`
  - `flask-login`
  - `python-dotenv`
  - `psycopg2` (o `psycopg2-binary`)

---

## Método de ejecución

1. Crea la base de datos `Inventario` en PostgreSQL y ejecuta [`schema.sql`](./schema.sql):

   ```bash
   psql -U postgres -c "CREATE DATABASE \"Inventario\";"
   psql -U postgres -d Inventario -f schema.sql
   ```

2. Ubícate en la carpeta del proyecto e instala las dependencias:

   ```bash
   cd 2.5.Autenticacion
   python -m venv venv
   # Windows (PowerShell): .\venv\Scripts\Activate.ps1
   # macOS / Linux:        source venv/bin/activate
   pip install flask flask-login python-dotenv psycopg2-binary
   ```

3. Verifica tu archivo `.env` y ejecuta la aplicación:

   ```bash
   python run.py
   ```

4. Flujo de prueba en el navegador:
   - Registra un usuario en `http://127.0.0.1:5000/auth/register`
   - Inicia sesión en `http://127.0.0.1:5000/auth/login`
   - Accede a la vista protegida en `http://127.0.0.1:5000/products/`
   - Cierra sesión en `http://127.0.0.1:5000/auth/logout`

---

## Propuestas de práctica (retos sugeridos)

Para profundizar en autenticación, sesiones y rutas protegidas, intenta resolver estos retos:

1. **Habilitar `SECRET_KEY` y mostrar mensajes `flash()`:** define `SECRET_KEY` en `.env` y `config.py`, y muestra los mensajes de error o confirmación dentro de `login.html` y `register.html`.
2. **Navegación de usuario y botón de cierre de sesión:** agrega enlaces entre login y registro, y muestra en `indexProducts.html` el nombre del usuario autenticado (`current_user`) junto con un botón funcional para cerrar sesión.
3. **Alta de productos protegida:** agrega un formulario protegido con `@login_required` dentro del blueprint `products` para insertar nuevos productos en la tabla `Products` y verlos reflejados en el listado.
4. **Validaciones en el registro:** exige una longitud mínima para la contraseña y un campo de confirmación de contraseña antes de guardar el usuario en PostgreSQL, informando al usuario si no coinciden.

---

> [← Volver al índice del repositorio](../README.md)
