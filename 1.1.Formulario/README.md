# 1.1. Formulario — Introducción a Flask

Aplicación web de ejemplo desarrollada con **Flask** que ilustra el manejo de rutas básicas, el renderizado de plantillas HTML con **Jinja2**, la vinculación de archivos estáticos CSS y el procesamiento de formularios mediante peticiones HTTP `GET` y `POST`.

---

## Estructura del proyecto

```text
1.1.Formulario/
├── app.py                        # Aplicación principal de Flask (rutas "/" y "/formularios")
├── static/
│   └── styles.css                # Hoja de estilos CSS compartida por las plantillas
├── templates/
│   ├── Index.html                # Vista principal renderizada en la ruta "/"
│   ├── formularios.html          # Formulario interactivo de saludo dinámico ("/formularios")
│   └── variables.html            # Plantilla de ejemplo para el paso de variables con Jinja2
├── requirements.txt              # Dependencias del proyecto (Flask)
└── README.md                     # Documentación de la práctica
```

### Rutas definidas en `app.py`

| Ruta | Métodos HTTP | Plantilla | Descripción |
| :--- | :--- | :--- | :--- |
| `/` | `GET` | `Index.html` | Página de inicio que muestra una vista HTML renderizada por Flask. |
| `/formularios` | `GET`, `POST` | `formularios.html` | Muestra un formulario para ingresar un nombre, procesa el envío por `POST` y devuelve un saludo dinámico junto con la fecha y hora actual del servidor. |

> **Nota sobre `variables.html`**: esta plantilla se incluye como ejemplo de interpolación de variables con Jinja2 (`nombre`, `version_py`, `fecha`), pero actualmente no está asociada a ninguna ruta en `app.py`.

---

## Requisitos

- **Python 3.9 o superior**
- Dependencias listadas en `requirements.txt` (`flask==3.1.2`)

---

## Método de ejecución

1. Ubícate dentro de la carpeta del proyecto:

   ```bash
   cd 1.1.Formulario
   ```

2. *(Opcional, recomendado)* Crea y activa un entorno virtual:

   ```bash
   python -m venv venv
   ```

   - **Windows (PowerShell):**
     ```powershell
     .\venv\Scripts\Activate.ps1
     ```
   - **Windows (CMD):**
     ```cmd
     venv\Scripts\activate
     ```
   - **macOS / Linux:**
     ```bash
     source venv/bin/activate
     ```

3. Instala las dependencias del proyecto:

   ```bash
   pip install -r requirements.txt
   ```

4. Inicia el servidor de desarrollo de Flask:

   ```bash
   flask --app app run --debug
   ```

   *(También puedes iniciarlo sin modo depuración usando `flask --app app run` o `python -m flask --app app run`.)*

5. Abre las rutas en tu navegador:
   - Vista principal: `http://127.0.0.1:5000/`
   - Formulario interactivo: `http://127.0.0.1:5000/formularios`

> **Nota de compatibilidad (macOS / Linux):** en `app.py` la ruta `/` solicita `"index.html"` en minúsculas mientras que el archivo en `templates/` se llama `Index.html`. En Windows funciona sin cambios, pero en sistemas sensibles a mayúsculas y minúsculas conviene renombrar `Index.html` a `index.html` o ajustar el nombre en `app.py`.

---

## Propuestas de práctica (retos sugeridos)

Para reforzar lo aprendido en esta práctica, intenta implementar los siguientes cambios por tu cuenta:

1. **Activar la plantilla `variables.html`:** crea una nueva ruta `/variables` en `app.py` que envíe dinámicamente el nombre del estudiante, la versión actual de Python del entorno y la fecha del servidor para renderizar dicha vista.
2. **Ampliar el formulario de saludo:** agrega un campo adicional en `formularios.html` (por ejemplo, correo electrónico o edad), valida en el servidor que no llegue vacío y muestra ambos datos en el mensaje de respuesta.
3. **Menú de navegación entre vistas:** incorpora enlaces sencillos en las plantillas para moverse entre `/`, `/formularios` y `/variables` sin necesidad de escribir las rutas manualmente en la barra del navegador.
4. **Mejoras visuales y compatibilidad:** unifica el nombre de `Index.html` a minúsculas para que funcione igual en Windows, macOS y Linux, y añade estilos en `static/styles.css` para diferenciar visualmente los mensajes de éxito y de advertencia.

---

> [← Volver al índice del repositorio](../README.md)
