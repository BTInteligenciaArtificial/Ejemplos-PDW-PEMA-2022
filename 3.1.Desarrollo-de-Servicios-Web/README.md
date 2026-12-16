# 3.1. Desarrollo de Servicios Web — Manejo de Errores, Excepciones y Seguridad en APIs con Flask

> Ejemplos prácticos con **Flask** orientados al desarrollo de servicios web RESTful: validación de datos de entrada, manejo estructurado de excepciones con respuestas JSON y autenticación básica mediante encabezados HTTP (`Authorization`).

---

## ¿Qué hace este proyecto?

Esta práctica reúne dos **Blueprints** independientes enfocados en buenas prácticas al construir endpoints de API en Flask:

1. **Validación y manejo de excepciones ([`App.py`](./App.py)):** expone un endpoint `POST` para dividir dos números (`dividendo` y `divisor`), diferenciando errores lógicos del cliente (`400`), excepciones específicas (`ZeroDivisionError`, `TypeError`) y errores inesperados del servidor (`500`).
2. **Autenticación por token y borrado seguro ([`Blueprints/secure.py`](./Blueprints/secure.py)):** expone un endpoint `DELETE` sobre una lista simulada de productos, exigiendo un token en el encabezado `Authorization` (`401`) y capturando índices fuera de rango (`IndexError` → `404`).

---

## Arquitectura y cómo está hecho

Ambos módulos están implementados como **Blueprints** de Flask listos para registrarse en una aplicación principal:

```text
3.1.Desarrollo de Servicios Web/
├── App.py                 # Blueprint "api_errores" (/calcular/division)
├── Blueprints/
│   └── secure.py          # Blueprint "secure" (/borrar-producto/<int:index>)
└── README.md              # Documentación de la práctica
```

### Detalle de archivos

| Archivo | Blueprint | Descripción |
| :--- | :--- | :--- |
| [`App.py`](./App.py) | `api_bp` (`api_errores`) | Define `POST /calcular/division` con validación explícita de campos JSON y captura de `ZeroDivisionError`, `TypeError` y `Exception`. |
| [`Blueprints/secure.py`](./Blueprints/secure.py) | `secure_bp` (`secure`) | Define `DELETE /borrar-producto/<int:index>` sobre `productos = ["Laptop", "Mouse", "Teclado"]`, validando el header `Authorization` (`"12345"`) y capturando `IndexError` y `Exception`. |

---

## Endpoints definidos

| Ruta | Método | Blueprint | Códigos HTTP | Descripción |
| :--- | :--- | :--- | :--- | :--- |
| `/calcular/division` | `POST` | `api_bp` | `200`, `400`, `500` | Divide `dividendo / divisor` a partir de un cuerpo JSON. Devuelve `400` si faltan datos, si `divisor` es `0` o si los valores no son numéricos. |
| `/borrar-producto/<int:index>` | `DELETE` | `secure_bp` | `200`, `401`, `404`, `500` | Elimina un elemento de `productos` por índice. Devuelve `401` si el header `Authorization` es distinto de `"12345"` y `404` si el índice no existe. |

---

## Requisitos

- **Python 3.9 o superior**
- `flask`

---

## Cómo probar los Blueprints

Como [`App.py`](./App.py) y [`Blueprints/secure.py`](./Blueprints/secure.py) exportan Blueprints (`api_bp` y `secure_bp`), puedes registrarlos desde un archivo de entrada `main.py` (o dentro de una Application Factory):

```python
from flask import Flask
from App import api_bp
from Blueprints.secure import secure_bp

app = Flask(__name__)
app.register_blueprint(api_bp)
app.register_blueprint(secure_bp)

if __name__ == "__main__":
    app.run(debug=True)
```

### Ejemplos de peticiones (`curl`)

1. **División válida (`POST /calcular/division`):**

   ```bash
   curl -X POST http://127.0.0.1:5000/calcular/division \
     -H "Content-Type: application/json" \
     -d '{"dividendo": 10, "divisor": 2}'
   ```

2. **División entre cero (devuelve `400`):**

   ```bash
   curl -X POST http://127.0.0.1:5000/calcular/division \
     -H "Content-Type: application/json" \
     -d '{"dividendo": 10, "divisor": 0}'
   ```

3. **Eliminar producto sin token (devuelve `401`) y con token válido (devuelve `200`):**

   ```bash
   curl -X DELETE http://127.0.0.1:5000/borrar-producto/0

   curl -X DELETE http://127.0.0.1:5000/borrar-producto/0 \
     -H "Authorization: 12345"
   ```

---

## Propuestas de práctica (retos sugeridos)

1. **Prefijos de URL:** registra `api_bp` y `secure_bp` bajo un prefijo común como `/api/v1`.
2. **Autenticación con `Bearer`:** adapta la validación en [`Blueprints/secure.py`](./Blueprints/secure.py) para aceptar el formato estándar `Authorization: Bearer <token>` y leer el token desde una variable de entorno.
3. **Más endpoints de CRUD:** agrega rutas `GET` y `POST` en `secure_bp` para listar y agregar productos validando que el cuerpo JSON contenga el nombre del producto.
