# Ejemplos PDW — PEMA 2022

> Colección de proyectos prácticos de **Patrones de Diseño Web (PDW)** enfocados en la construcción de aplicaciones web con **Python y Flask**, desde los fundamentos de rutas, plantillas y formularios, pasando por arquitectura modular, bases de datos PostgreSQL, autenticación y servicios web RESTful, hasta la integración de modelos de **Machine Learning** y **Visión por Computadora**.

![Python](https://img.shields.io/badge/Python-3.11%2B-3776AB?style=flat-square&logo=python&logoColor=white)
![Flask](https://img.shields.io/badge/Flask-Web%20Framework-000000?style=flat-square&logo=flask&logoColor=white)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-Database-4169E1?style=flat-square&logo=postgresql&logoColor=white)
![scikit-learn](https://img.shields.io/badge/scikit--learn-Machine%20Learning-F7931E?style=flat-square&logo=scikitlearn&logoColor=white)
![YOLOv8](https://img.shields.io/badge/Ultralytics-YOLOv8--Pose-111F68?style=flat-square&logo=yolo&logoColor=white)
![OpenCV](https://img.shields.io/badge/OpenCV-Computer%20Vision-5C3EE8?style=flat-square&logo=opencv&logoColor=white)
![HTML5](https://img.shields.io/badge/HTML5%20%2F%20CSS3-Frontend-E34F26?style=flat-square&logo=html5&logoColor=white)

---

## Acerca del repositorio

Este repositorio reúne los ejercicios y proyectos de ejemplo desarrollados para la asignatura de **Patrones de Diseño Web (PDW)** (PEMA 2022) del **Bachillerato Tecnológico en Inteligencia Artificial** de la **Escuela Industrial y Preparatoria Técnica Álvaro Obregón (EIAO)**.

Cada carpeta corresponde a una práctica independiente y autocontenida —con su propia documentación de arquitectura, estructura de archivos, guía de ejecución y **propuestas de práctica (retos sugeridos)**— organizada de forma progresiva por etapa:

1. **Etapa 1 — Fundamentos web con Flask (`1.x`):** definición de rutas, motor de plantillas Jinja2, recursos estáticos y manejo de formularios HTTP (`GET` y `POST`).
2. **Etapa 2 — Arquitectura web, bases de datos y autenticación (`2.x`):** persistencia en PostgreSQL (`psycopg2`), modularización con Blueprints, gestión de entornos con `.env` y `Config`, patrón Application Factory (`create_app`) y control de sesiones con `Flask-Login`.
3. **Etapa 3 — Desarrollo de servicios web y APIs RESTful (`3.x`):** validación de entradas JSON, manejo estructurado de excepciones y códigos de estado HTTP, y protección de endpoints mediante encabezados `Authorization` en Blueprints de Flask.
4. **Etapa 4 — Aplicaciones web con Inteligencia Artificial (`4.x`):** despliegue de modelos de clasificación con `scikit-learn` y `pickle`, así como visión por computadora en tiempo real con **YOLOv8-Pose** y **OpenCV** detrás de interfaces web interactivas.

---

## Catálogo de proyectos

| Etapa | Proyecto | Enfoque | Tecnologías | Descripción | Retos prácticos |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Etapa 1 | [1.1.Formulario](./1.1.Formulario/README.md) | Fundamentos de Flask | Python, Flask, Jinja2, HTML, CSS | Rutas básicas, renderizado de plantillas, estilos estáticos y procesamiento de formularios `GET`/`POST`. | [Ver propuestas](./1.1.Formulario/README.md#propuestas-de-pr%C3%A1ctica-retos-sugeridos) |
| Etapa 2 | [2.1.Pagina-base-de-datos](./2.1.Pagina-base-de-datos/README.md) | CRUD con PostgreSQL | Python, Flask, PostgreSQL, `psycopg2`, Jinja2 | Conexión a PostgreSQL y operaciones CRUD (`Create`, `Read`, `Update`, `Delete`) sobre la tabla `usuarios`. | [Ver propuestas](./2.1.Pagina-base-de-datos/README.md#propuestas-de-pr%C3%A1ctica-retos-sugeridos) |
| Etapa 2 | [2.2.Blueprints](./2.2.Blueprints/README.md) | Modularización de rutas | Python, Flask, Blueprints, Jinja2 | División de la aplicación en módulos independientes (`users` y `products`) con prefijos de URL y plantillas dedicadas. | [Ver propuestas](./2.2.Blueprints/README.md#propuestas-de-pr%C3%A1ctica-retos-sugeridos) |
| Etapa 2 | [2.3.Configuracion-entornos](./2.3.Configuracion-entornos/README.md) | Variables de entorno | Python, Flask, `python-dotenv`, PostgreSQL, CSS | Desacoplamiento de credenciales en `.env`, clase `Config` y acceso mediante `current_app.config`. | [Ver propuestas](./2.3.Configuracion-entornos/README.md#propuestas-de-pr%C3%A1ctica-retos-sugeridos) |
| Etapa 2 | [2.4.Application-factory](./2.4.Application-factory/README.md) | Application Factory | Python, Flask, Blueprints, `python-dotenv` | Patrón `create_app(Config)` dentro del paquete `app/` combinando configuración de entorno y blueprints. | [Ver propuestas](./2.4.Application-factory/README.md#propuestas-de-pr%C3%A1ctica-retos-sugeridos) |
| Etapa 2 | [2.5.Autenticacion](./2.5.Autenticacion/README.md) | Autenticación y sesiones | Python, Flask, `Flask-Login`, Werkzeug, PostgreSQL | Registro con contraseñas hasheadas, login/logout, conexión en `flask.g` y rutas protegidas con `@login_required`. | [Ver propuestas](./2.5.Autenticacion/README.md#propuestas-de-pr%C3%A1ctica-retos-sugeridos) |
| Etapa 3 | [3.1.Desarrollo-de-Servicios-Web](./3.1.Desarrollo-de-Servicios-Web/README.md) | Servicios Web / API REST | Python, Flask, Blueprints, JSON | Validación de datos JSON, manejo estructurado de excepciones (`400`, `404`, `500`) y endpoints protegidos por token en `Authorization` (`401`). | [Ver propuestas](./3.1.Desarrollo-de-Servicios-Web/README.md#propuestas-de-pr%C3%A1ctica-retos-sugeridos) |
| Etapa 4 | [4.1.Clasificador-iris-AS](./4.1.Clasificador-iris-AS/README.md) | Aprendizaje Supervisado | Python, Flask, scikit-learn, NumPy, Pickle | Aplicación web que clasifica flores Iris (Setosa, Versicolor o Virginica) mediante un modelo Random Forest. | [Ver propuestas](./4.1.Clasificador-iris-AS/README.md#propuestas-de-pr%C3%A1ctica-retos-sugeridos) |
| Etapa 4 | [4.2.Clasificador-iris-ANS](./4.2.Clasificador-iris-ANS/README.md) | Aprendizaje No Supervisado | Python, Flask, scikit-learn, NumPy, Pickle | Espacio del clasificador de Iris orientado a técnicas de aprendizaje no supervisado (basado en la plantilla de Flask + ML). | [Ver propuestas](./4.2.Clasificador-iris-ANS/README.md#propuestas-de-pr%C3%A1ctica-retos-sugeridos) |
| Etapa 4 | [4.3.Detector-poses-yolo](./4.3.Detector-poses-yolo/README.md) | Visión por Computadora | Python, Flask, Ultralytics (`YOLOv8-Pose`), OpenCV | Detección de 17 puntos clave (*keypoints*) del cuerpo humano en tiempo real desde la webcam con transmisión de video en Flask. | [Ver experimento](./4.3.Detector-poses-yolo/README.md#para-experimentar-coordenadas-de-los-keypoints-manual-p%C3%A1g-139) |

---

## Estructura general

```text
Ejemplos-PDW-PEMA-2022/
├── 1.1.Formulario/                   # Práctica 1.1: rutas, plantillas y formularios en Flask
├── 2.1.Pagina-base-de-datos/         # Práctica 2.1: CRUD en Flask con PostgreSQL (psycopg2)
├── 2.2.Blueprints/                   # Práctica 2.2: modularización de rutas con Blueprints
├── 2.3.Configuracion-entornos/       # Práctica 2.3: configuración de entornos con .env y Config
├── 2.4.Application-factory/          # Práctica 2.4: patrón Application Factory (create_app)
├── 2.5.Autenticacion/                # Práctica 2.5: autenticación, sesiones y rutas protegidas
├── 3.1.Desarrollo-de-Servicios-Web/  # Práctica 3.1: servicios web REST, manejo de errores y seguridad en APIs
├── 4.1.Clasificador-iris-AS/         # Práctica 4.1: clasificador Iris (Aprendizaje Supervisado)
├── 4.2.Clasificador-iris-ANS/        # Práctica 4.2: clasificador Iris (Aprendizaje No Supervisado)
├── 4.3.Detector-poses-yolo/          # Práctica 4.3: detector de poses en tiempo real (YOLOv8-Pose + OpenCV)
├── .gitignore                        # Reglas de exclusión para entornos virtuales, caché y .env
└── README.md                         # Documentación general del repositorio
```

---

## Requisitos generales

Para ejecutar cualquiera de los proyectos incluidos se recomienda contar con:

- **Python 3.11 o superior** (algunos proyectos de Machine Learning han sido probados hasta Python 3.14).
- **pip** para la instalación de dependencias.
- **Entornos virtuales (`venv`)** para aislar las dependencias de cada práctica.
- **PostgreSQL** instalado y en ejecución para las prácticas de base de datos (`2.1`, `2.3` y `2.5`), ejecutando el archivo `schema.sql` correspondiente.
- **Archivo `.env` local** para las prácticas que utilizan variables de entorno (`2.3`, `2.4` y `2.5`), ya que `.env` está excluido del control de versiones en `.gitignore`.
- **Cliente HTTP** (`curl`, Postman o Thunder Client) para probar las peticiones JSON y encabezados de la práctica de servicios web (`3.1`).
- **Cámara web (webcam)** disponible en el equipo local para la práctica de detección de poses en tiempo real (`4.3`).

---

## Inicio rápido

1. Clona el repositorio en tu equipo:

   ```bash
   git clone https://github.com/BTInteligenciaArtificial/Ejemplos-PDW-PEMA-2022.git
   cd Ejemplos-PDW-PEMA-2022
   ```

2. Ingresa a la carpeta del proyecto que desees ejecutar (por ejemplo, `2.5.Autenticacion`):

   ```bash
   cd 2.5.Autenticacion
   ```

3. Consulta el archivo `README.md` dentro de cada carpeta para revisar su arquitectura, estructura de archivos, dependencias y comandos de ejecución.

---

## Créditos

Repositorio mantenido por **BTInteligenciaArtificial** como material de apoyo para **Patrones de Diseño Web (PEMA 2022)**.
