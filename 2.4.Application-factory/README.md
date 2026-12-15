# 2.4. Application Factory — Patrón Fábrica de Aplicaciones en Flask

> Aplicación web con **Flask** que combina **Blueprints**, **configuración por variables de entorno (`.env`)** y el patrón **Application Factory (`create_app`)** dentro de un paquete `app/`, sentando la estructura profesional estándar para proyectos Flask escalables.

---

## ¿Qué hace este proyecto?

Esta práctica integra los conceptos de las prácticas [2.2](../2.2.Blueprints/README.md) y [2.3](../2.3.Configuracion-entornos/README.md) bajo una arquitectura de **fábrica de aplicaciones**:

1. Encapsula la creación, configuración y registro de blueprints dentro de una función `create_app(Config)` en [`app/__init__.py`](./app/__init__.py).
2. Separa el **arranque del servidor** ([`run.py`](./run.py)) de la **definición del paquete de la aplicación** (`app/`).
3. Organiza los módulos funcionales (`auth` y `products`), las plantillas y los archivos estáticos dentro del paquete `app/`.

---

## Arquitectura y cómo está hecho

El proyecto implementa el patrón oficial **Application Factory** recomendado por la documentación de Flask:

```text
[.env] ──▶ [config.py] (Clase Config)
               │
               ▼
           [run.py] ──(app = create_app(Config))──▶ [app/__init__.py]
                                                         ├── app.config.from_object(Config)
                                                         ├── route("/") ──▶ [app/templates/index.html]
                                                         ├── /auth      ──▶ [app/blueprints/auth.py] ──▶ [auth.html]
                                                         └── /products  ──▶ [app/blueprints/products.py] ──▶ [products.html]
```

### ¿Por qué usar Application Factory?
- **Múltiples configuraciones:** permite instanciar la aplicación con distintas clases de configuración (desarrollo, pruebas, producción) sin modificar el código interno.
- **Prevención de importaciones circulares:** al crear `app` dentro de `create_app()` en lugar de hacerlo a nivel global, los blueprints y extensiones se registran de forma limpia y ordenada.
- **Mejor testabilidad:** facilita crear instancias aisladas de la aplicación durante pruebas automatizadas.

---

## Estructura del código

```text
2.4.Application-factory/
├── .env                              # Variables de entorno locales (no versionar en Git)
├── config.py                         # Carga .env y define la clase Config
├── run.py                            # Script de arranque: invoca create_app(Config) y ejecuta app.run()
├── app/
│   ├── __init__.py                   # Fábrica create_app(Config): configura app y registra blueprints
│   ├── blueprints/
│   │   ├── auth.py                   # Blueprint "auth" (prefijo "/auth")
│   │   └── products.py               # Blueprint "products" (prefijo "/products")
│   ├── static/                       # Carpeta para archivos estáticos del paquete app
│   └── templates/
│       ├── index.html                # Plantilla de inicio ("/")
│       ├── auth.html                 # Plantilla del módulo de autenticación ("/auth/")
│       └── products.html             # Plantilla del módulo de productos ("/products/")
└── README.md                         # Documentación de la práctica
```

### Detalle de archivos

| Archivo | Rol en la arquitectura | Descripción |
| :--- | :--- | :--- |
| [`run.py`](./run.py) | Punto de entrada | Importa `create_app` desde `app` y `Config` desde `config`, construye `app` y arranca el servidor. |
| [`config.py`](./config.py) | Configuración | Carga `.env` con `load_dotenv()` y expone `DEBUG`, `DB_HOST`, `DB_USER`, `DB_PASSWORD` y `DB_NAME`. |
| [`app/__init__.py`](./app/__init__.py) | Application Factory | Define `create_app(Config)`: crea `Flask(__name__)`, carga `Config`, registra `auth_bp` y `products_bp` y declara `/`. |
| [`app/blueprints/auth.py`](./app/blueprints/auth.py) | Blueprint `auth` | Define la ruta `/` (montada en `/auth/`) que renderiza `auth.html`. |
| [`app/blueprints/products.py`](./app/blueprints/products.py) | Blueprint `products` | Define la ruta `/` (montada en `/products/`) que renderiza `products.html`. |
| [`app/templates/index.html`](./app/templates/index.html) | Vista principal | Página raíz de la aplicación. |
| [`app/templates/auth.html`](./app/templates/auth.html) | Vista de autenticación | Plantilla servida por `auth_bp`. |
| [`app/templates/products.html`](./app/templates/products.html) | Vista de productos | Plantilla servida por `products_bp`. |

---

## Rutas definidas

| Ruta completa | Origen | Método HTTP | Plantilla | Descripción |
| :--- | :--- | :--- | :--- | :--- |
| `/` | [`app/__init__.py`](./app/__init__.py) | `GET` | [`index.html`](./app/templates/index.html) | Vista principal de la aplicación. |
| `/auth/` | [`app/blueprints/auth.py`](./app/blueprints/auth.py) | `GET` | [`auth.html`](./app/templates/auth.html) | Vista del módulo de autenticación. |
| `/products/` | [`app/blueprints/products.py`](./app/blueprints/products.py) | `GET` | [`products.html`](./app/templates/products.html) | Vista del módulo de productos. |

---

## Variables de entorno esperadas (`.env`)

```env
FLASK_DEBUG=True
DB_HOST=localhost
DB_USER=postgres
DB_PASSWORD=1234
DB_NAME=Registros
```

---

## Requisitos

- **Python 3.9 o superior**
- Dependencias de Python:
  - `flask`
  - `python-dotenv`

---

## Método de ejecución

1. Ubícate en la carpeta del proyecto e instala las dependencias:

   ```bash
   cd 2.4.Application-factory
   python -m venv venv
   # Windows (PowerShell): .\venv\Scripts\Activate.ps1
   # macOS / Linux:        source venv/bin/activate
   pip install flask python-dotenv
   ```

2. Verifica que el archivo `.env` esté configurado en la raíz de esta práctica.

3. Inicia el servidor:

   ```bash
   python run.py
   ```

4. Abre en tu navegador:
   - Inicio: `http://127.0.0.1:5000/`
   - Autenticación: `http://127.0.0.1:5000/auth/`
   - Productos: `http://127.0.0.1:5000/products/`

---

## Propuestas de práctica (retos sugeridos)

Para dominar el patrón Application Factory, intenta implementar las siguientes mejoras:

1. **Mover la ruta raíz a su propio Blueprint:** crea un blueprint `main` dentro de `app/blueprints/` para trasladar la ruta `/` fuera de `app/__init__.py`, dejando a `create_app()` enfocada únicamente en ensamblar la aplicación.
2. **Página personalizada de error `404`:** registra un manejador de errores dentro de `create_app()` que renderice una plantilla propia cuando el usuario visite una URL inexistente.
3. **Plantilla base y estilos en `app/static/`:** agrega una plantilla base común con barra de navegación hacia `/`, `/auth/` y `/products/`, acompañada de una hoja de estilos CSS dentro de `app/static/`.
4. **Selección dinámica de entorno al arrancar:** permite elegir desde `.env` qué clase de configuración recibe `create_app()` en `run.py` (por ejemplo, desarrollo o pruebas).

---

> [← Volver al índice del repositorio](../README.md)
