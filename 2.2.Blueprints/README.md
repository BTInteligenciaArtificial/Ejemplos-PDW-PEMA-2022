# 2.2. Blueprints — Modularización de Rutas en Flask

> Aplicación web de ejemplo con **Flask** que introduce el patrón de **Blueprints** para dividir una aplicación en módulos funcionales independientes (`users` y `products`), cada uno con su propio prefijo de URL y sus propias plantillas HTML.

---

## ¿Qué hace este proyecto?

A medida que una aplicación Flask crece, concentrar todas las rutas en un solo archivo dificulta el mantenimiento. Esta práctica muestra cómo:

1. Definir **Blueprints** independientes por dominio funcional: usuarios ([`blueprints/users.py`](./blueprints/users.py)) y productos ([`blueprints/products.py`](./blueprints/products.py)).
2. Registrar ambos módulos en el punto de entrada [`main.py`](./main.py) con prefijos de URL dedicados (`/users` y `/products`).
3. Organizar las plantillas HTML en subcarpetas por módulo (`templates/usersBP/` y `templates/productsBP/`).

---

## Arquitectura y cómo está hecho

El proyecto implementa una **arquitectura modular por dominio (Blueprints)**:

```text
[main.py] (Aplicación Flask principal: "/")
   ├── register_blueprint(users_bp, url_prefix="/users")
   │       └── [blueprints/users.py] ────▶ [templates/usersBP/*.html]
   │
   └── register_blueprint(products_bp, url_prefix="/products")
           └── [blueprints/products.py] ──▶ [templates/productsBP/*.html]
```

### Decisiones de diseño destacadas
- **Separación de responsabilidades:** [`main.py`](./main.py) únicamente crea la instancia `Flask`, registra los blueprints y expone la ruta raíz `/`.
- **Prefijos de URL (`url_prefix`):** cada blueprint define rutas relativas (`/` y `/users` o `/products`) que se montan automáticamente bajo su prefijo al registrarse.
- **Paquete Python explícito:** la carpeta `blueprints/` incluye [`blueprints/__init__.py`](./blueprints/__init__.py) para permitir importaciones limpias (`from blueprints.users import users_bp`).
- **Aislamiento de vistas:** las plantillas se agrupan en subcarpetas por blueprint (`usersBP/` y `productsBP/`) para evitar colisiones de nombres.

---

## Estructura del código

```text
2.2.Blueprints/
├── main.py                              # Punto de entrada: instancia Flask y registra los blueprints
├── blueprints/
│   ├── __init__.py                      # Marca blueprints/ como paquete Python
│   ├── users.py                         # Blueprint "users" (prefijo "/users")
│   └── products.py                      # Blueprint "products" (prefijo "/products")
├── templates/
│   ├── usersBP/
│   │   ├── indexUsers.html              # Vista principal del módulo de usuarios ("/users/")
│   │   └── users.html                   # Subvista de usuarios ("/users/users")
│   └── productsBP/
│       ├── indexProducts.html           # Vista principal del módulo de productos ("/products/")
│       └── products.html                # Subvista de productos ("/products/products")
└── README.md                            # Documentación de la práctica
```

### Detalle de archivos

| Archivo | Rol en la arquitectura | Descripción |
| :--- | :--- | :--- |
| [`main.py`](./main.py) | Punto de entrada | Crea `app = Flask(__name__)`, registra `users_bp` y `products_bp` con sus prefijos y define `/`. |
| [`blueprints/__init__.py`](./blueprints/__init__.py) | Inicializador de paquete | Permite importar los módulos dentro de `blueprints/`. |
| [`blueprints/users.py`](./blueprints/users.py) | Blueprint de usuarios | Crea `users_bp` y define las rutas `/` y `/users`. |
| [`blueprints/products.py`](./blueprints/products.py) | Blueprint de productos | Crea `products_bp` y define las rutas `/` y `/products`. |
| [`templates/usersBP/indexUsers.html`](./templates/usersBP/indexUsers.html) | Vista HTML | Página de inicio del módulo de usuarios. |
| [`templates/usersBP/users.html`](./templates/usersBP/users.html) | Vista HTML | Subpágina del módulo de usuarios. |
| [`templates/productsBP/indexProducts.html`](./templates/productsBP/indexProducts.html) | Vista HTML | Página de inicio del módulo de productos. |
| [`templates/productsBP/products.html`](./templates/productsBP/products.html) | Vista HTML | Subpágina del módulo de productos. |

---

## Rutas definidas

| Ruta completa | Blueprint | Método HTTP | Plantilla / Respuesta | Descripción |
| :--- | :--- | :--- | :--- | :--- |
| `/` | App principal ([`main.py`](./main.py)) | `GET` | `<h1>Index</h1>` | Página raíz de la aplicación. |
| `/users/` | `users_bp` ([`users.py`](./blueprints/users.py)) | `GET` | [`usersBP/indexUsers.html`](./templates/usersBP/indexUsers.html) | Vista principal del módulo de usuarios. |
| `/users/users` | `users_bp` ([`users.py`](./blueprints/users.py)) | `GET` | [`usersBP/users.html`](./templates/usersBP/users.html) | Subruta secundaria del módulo de usuarios. |
| `/products/` | `products_bp` ([`products.py`](./blueprints/products.py)) | `GET` | [`productsBP/indexProducts.html`](./templates/productsBP/indexProducts.html) | Vista principal del módulo de productos. |
| `/products/products` | `products_bp` ([`products.py`](./blueprints/products.py)) | `GET` | [`productsBP/products.html`](./templates/productsBP/products.html) | Subruta secundaria del módulo de productos. |

---

## Requisitos

- **Python 3.9 o superior**
- `flask`

---

## Método de ejecución

1. Ubícate en la carpeta del proyecto e instala Flask (se recomienda un entorno virtual):

   ```bash
   cd 2.2.Blueprints
   python -m venv venv
   # Windows (PowerShell): .\venv\Scripts\Activate.ps1
   # macOS / Linux:        source venv/bin/activate
   pip install flask
   ```

2. Inicia el servidor:

   ```bash
   python main.py
   ```

3. Prueba las rutas en tu navegador:
   - Inicio: `http://127.0.0.1:5000/`
   - Usuarios: `http://127.0.0.1:5000/users/` y `http://127.0.0.1:5000/users/users`
   - Productos: `http://127.0.0.1:5000/products/` y `http://127.0.0.1:5000/products/products`

---

## Propuestas de práctica (retos sugeridos)

Para afianzar el uso de Blueprints y la organización modular, intenta agregar lo siguiente:

1. **Crear un tercer Blueprint:** agrega un nuevo módulo dentro de `blueprints/` (por ejemplo, `categories` o `orders`), regístralo en `main.py` con su propio prefijo de URL y crea su subcarpeta correspondiente en `templates/`.
2. **Plantilla de inicio con navegación dinámica:** sustituye el texto plano de la ruta `/` en `main.py` por una plantilla HTML que incluya enlaces hacia todas las rutas de `users` y `products` generados dinámicamente con `url_for`.
3. **Herencia de plantillas (`base.html`):** diseña una plantilla base con una barra de navegación compartida y haz que las vistas de `usersBP/` y `productsBP/` hereden de ella.
4. **Ruta con parámetro dinámico:** añade una subruta en cualquiera de los blueprints que reciba un identificador en la URL (por ejemplo, un detalle de usuario o de producto) y lo muestre en pantalla.

---

> [← Volver al índice del repositorio](../README.md)
