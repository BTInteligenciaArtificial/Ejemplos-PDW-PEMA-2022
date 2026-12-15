# Ejemplos PDW — PEMA 2022

> Colección de proyectos prácticos de **Programación y Desarrollo Web (PDW)** enfocados en la construcción de aplicaciones web con **Python y Flask**, desde los fundamentos de rutas, plantillas y formularios hasta la integración de modelos de **Machine Learning**.

![Python](https://img.shields.io/badge/Python-3.11%2B-3776AB?style=flat-square&logo=python&logoColor=white)
![Flask](https://img.shields.io/badge/Flask-Web%20Framework-000000?style=flat-square&logo=flask&logoColor=white)
![scikit-learn](https://img.shields.io/badge/scikit--learn-Machine%20Learning-F7931E?style=flat-square&logo=scikitlearn&logoColor=white)
![HTML5](https://img.shields.io/badge/HTML5%20%2F%20CSS3-Frontend-E34F26?style=flat-square&logo=html5&logoColor=white)

---

## Acerca del repositorio

Este repositorio reúne los ejercicios y proyectos de ejemplo desarrollados para la asignatura de **Programación y Desarrollo Web** (PEMA 2022) del **Bachillerato Tecnológico en Inteligencia Artificial**.

Cada carpeta corresponde a una práctica independiente y autocontenida, organizada de forma progresiva:

1. **Fundamentos web con Flask**: definición de rutas, motor de plantillas Jinja2, recursos estáticos y manejo de formularios HTTP (`GET` y `POST`).
2. **Aplicaciones web con Inteligencia Artificial**: despliegue de modelos entrenados con `scikit-learn` y serializados con `pickle` detrás de interfaces web interactivas.

---

## Catálogo de proyectos

| Proyecto | Enfoque | Tecnologías | Descripción |
| :--- | :--- | :--- | :--- |
| [1.1.Formulario](./1.1.Formulario/README.md) | Fundamentos de Flask | Python, Flask, Jinja2, HTML, CSS | Rutas básicas, renderizado de plantillas, estilos estáticos y procesamiento de formularios `GET`/`POST`. |
| [4.1.Clasificador-iris-AS](./4.1.Clasificador-iris-AS/README.md) | Aprendizaje Supervisado | Python, Flask, scikit-learn, NumPy, Pickle | Aplicación web que clasifica flores Iris (Setosa, Versicolor o Virginica) mediante un modelo Random Forest. |
| [4.2.Clasificador-iris-ANS](./4.2.Clasificador-iris-ANS/README.md) | Aprendizaje No Supervisado | Python, Flask, scikit-learn, NumPy, Pickle | Espacio del clasificador de Iris orientado a técnicas de aprendizaje no supervisado (basado en la plantilla de Flask + ML). |

---

## Estructura general

```text
Ejemplos-PDW-PEMA-2022/
├── 1.1.Formulario/               # Práctica 1.1: rutas, plantillas y formularios en Flask
├── 4.1.Clasificador-iris-AS/     # Práctica 4.1: clasificador Iris (Aprendizaje Supervisado)
├── 4.2.Clasificador-iris-ANS/    # Práctica 4.2: clasificador Iris (Aprendizaje No Supervisado)
└── README.md                     # Documentación general del repositorio
```

---

## Requisitos generales

Para ejecutar cualquiera de los proyectos incluidos se recomienda contar con:

- **Python 3.11 o superior** (algunos proyectos de Machine Learning han sido probados hasta Python 3.14).
- **pip** para la instalación de dependencias.
- **Entornos virtuales (`venv`)** para aislar las dependencias de cada práctica.

---

## Inicio rápido

1. Clona el repositorio en tu equipo:

   ```bash
   git clone https://github.com/BTInteligenciaArtificial/Ejemplos-PDW-PEMA-2022.git
   cd Ejemplos-PDW-PEMA-2022
   ```

2. Ingresa a la carpeta del proyecto que desees ejecutar (por ejemplo, `1.1.Formulario`):

   ```bash
   cd 1.1.Formulario
   ```

3. Consulta el archivo `README.md` dentro de cada carpeta para revisar su estructura específica, dependencias y comandos de ejecución.

---

## Créditos

Repositorio mantenido por **BTInteligenciaArtificial** como material de apoyo para **Programación y Desarrollo Web (PEMA 2022)**.
