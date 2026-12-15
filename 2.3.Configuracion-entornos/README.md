# 2.3. Configuración de Entornos — Variables `.env` y `Config` en Flask

> Aplicación web con **Flask** y **PostgreSQL** que muestra cómo desacoplar las credenciales y parámetros de ejecución del código fuente utilizando archivos `.env`, `python-dotenv`, una clase `Config` y el contexto de aplicación `current_app`.

---

## ¿Qué hace este proyecto?

A diferencia de la práctica [2.1](../2.1.Pagina-base-de-datos/README.md), donde los datos de conexión estaban escritos directamente en el código, esta práctica:

1. Carga parámetros sensibles (`DB_HOST`, `DB_USER`, `DB_PASSWORD`, `DB_NAME`) y banderas de entorno (`FLASK_DEBUG`) desde un archivo `.env` mediante `python-dotenv`.
2. Centraliza dichos valores en la clase [`Config`](./config.py) y los inyecta en Flask con `app.config.from_object(Config)`.
3. Conecta a PostgreSQL leyendo la configuración activa desde `current_app.config` en [`connection.py`](./connection.py).
4. Consulta la tabla `usuarios` y muestra los registros en tarjetas estilizadas con CSS en [`templates/index.html`](./templates/index.html).

---

## Arquitectura y cómo está hecho

El flujo de configuración y acceso a datos sigue una **arquitectura desacoplada por configuración**:

```text
[.env] (Variables de entorno locales — ignorado por Git)
   │  load_dotenv() + os.getenv()
   ▼
[config.py] (Clase Config)
   │  app.config.from_object(Config)
   ▼
[app.py] (Ruta "/" con context manager `with connect() as conn:`)
   ├──▶ [connection.py] ──(current_app.config)──▶ [PostgreSQL: usuarios]
   └──▶ [templates/index.html] + [static/css/index.css]
```

### Decisiones de diseño destacadas
- **Seguridad y portabilidad:** las credenciales no se incrustan en el código Python; cada entorno (desarrollo, pruebas, producción) define su propio archivo `.env`.
- **Conversión de tipos en configuración:** en [`config.py`](./config.py), `FLASK_DEBUG` se convierte explícitamente a booleano (`os.getenv("FLASK_DEBUG").lower() == "true"`), ya que las variables de entorno siempre son cadenas de texto.
- **Uso de `current_app`:** [`connection.py`](./connection.py) evita importaciones circulares leyendo `current_app.config[...]` dentro del contexto de la petición activa.
- **Gestión segura de conexiones:** [`app.py`](./app.py) utiliza `with connect() as conn:` para asegurar la gestión de transacciones de la conexión.

---

## Estructura del código

```text
2.3.Configuracion-entornos/
├── .env                          # Variables de entorno locales (no versionar en Git)
├── config.py                     # Carga .env con python-dotenv y expone la clase Config
├── connection.py                 # Función connect() usando current_app.config y psycopg2
├── app.py                        # Aplicación Flask principal y ruta "/"
├── static/
│   └── css/
│       └── index.css             # Hoja de estilos para las tarjetas de usuarios
├── templates/
│   └── index.html                # Plantilla Jinja2 que renderiza los registros en tarjetas
└── README.md                     # Documentación de la práctica
```

### Detalle de archivos

| Archivo | Rol en la arquitectura | Descripción |
| :--- | :--- | :--- |
| [`.env`](./.env) | Variables de entorno | Define `FLASK_DEBUG`, `DB_HOST`, `DB_USER`, `DB_PASSWORD` y `DB_NAME`. |
| [`config.py`](./config.py) | Módulo de configuración | Ejecuta `load_dotenv()` y expone la clase `Config` con los parámetros tipados. |
| [`connection.py`](./connection.py) | Capa de conexión a datos | Define `connect()` leyendo los parámetros de PostgreSQL desde `current_app.config`. |
| [`app.py`](./app.py) | Punto de entrada / Controlador | Carga `Config` con `app.config.from_object(Config)`, consulta `usuarios` y renderiza `index.html`. |
| [`templates/index.html`](./templates/index.html) | Vista HTML (Jinja2) | Recorre `data` y genera una tarjeta (`.card`) con nombre, correo y contraseña por cada usuario. |
| [`static/css/index.css`](./static/css/index.css) | Estilos estáticos | Define el diseño visual de `.cards-container` y `.card`, vinculado mediante `url_for('static', ...)`. |

---

## Rutas definidas en [`app.py`](./app.py)

| Ruta | Método HTTP | Plantilla | Descripción |
| :--- | :--- | :--- | :--- |
| `/` | `GET` | [`index.html`](./templates/index.html) | Consulta `SELECT * FROM usuarios` en PostgreSQL y muestra cada registro en formato de tarjeta. |

---

## Variables de entorno esperadas (`.env`)

```env
FLASK_DEBUG=True
DB_HOST=localhost
DB_USER=postgres
DB_PASSWORD=1234
DB_NAME=registros
```

> **Importante:** el archivo `.env` está incluido en el `.gitignore` raíz del repositorio para evitar exponer credenciales en Git. Al clonar el proyecto, crea tu propio `.env` con las claves anteriores.

---

## Requisitos

- **Python 3.9 o superior**
- **PostgreSQL** con la base de datos `registros` y la tabla `usuarios` (puedes crearla con el [`schema.sql`](../2.1.Pagina-base-de-datos/schema.sql) de la práctica 2.1).
- Dependencias de Python:
  - `flask`
  - `python-dotenv`
  - `psycopg2` (o `psycopg2-binary`)

---

## Método de ejecución

1. Ubícate en la carpeta del proyecto e instala las dependencias:

   ```bash
   cd 2.3.Configuracion-entornos
   python -m venv venv
   # Windows (PowerShell): .\venv\Scripts\Activate.ps1
   # macOS / Linux:        source venv/bin/activate
   pip install flask python-dotenv psycopg2-binary
   ```

2. Asegúrate de tener configurado tu archivo `.env` con los datos de tu instancia de PostgreSQL.

3. Ejecuta la aplicación:

   ```bash
   python app.py
   ```

4. Abre `http://127.0.0.1:5000/` en tu navegador.

---

## Propuestas de práctica (retos sugeridos)

Para practicar la gestión profesional de entornos y configuración, intenta realizar estos ajustes:

1. **Plantilla de variables `.env.example`:** crea un archivo `.env.example` con los nombres de las variables necesarias pero sin valores sensibles, para que cualquier persona sepa cómo configurar el proyecto al clonarlo.
2. **Múltiples perfiles de configuración:** define clases derivadas de `Config` (por ejemplo, desarrollo y producción) y selecciona cuál cargar según una variable de entorno.
3. **Mejora de privacidad y diseño en las tarjetas:** oculta la contraseña en `templates/index.html`, muestra en su lugar el identificador o la fecha de registro del usuario y haz que las tarjetas sean responsivas en `static/css/index.css`.
4. **Manejo de errores de conexión o entorno:** controla el caso en que falte alguna variable en `.env` o PostgreSQL no esté encendido, mostrando un mensaje amigable en pantalla en lugar de un error sin capturar.

---

> [← Volver al índice del repositorio](../README.md)
