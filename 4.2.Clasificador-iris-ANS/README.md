# Clasificador Iris — Random Forest (Flask)

Aplicación web que clasifica una flor Iris (Setosa, Versicolor o Virginica)
a partir de 4 medidas, usando un Random Forest serializado con Pickle.

## Estructura
```
clasificador-iris-rf/
├── static/style.css
├── templates/index.html
├── app.py              # servidor Flask: rutas "/" y "/predecir"
├── supervisado.py      # entrena y guarda modelo_rf.pkl
├── modelo_rf.pkl       # modelo ya entrenado
└── requirements.txt
```

## Cómo ejecutarlo
```bash
python -m venv venv
# Windows:      venv\Scripts\activate
# macOS/Linux:  source venv/bin/activate

pip install -r requirements.txt

# Opcional: volver a entrenar y regenerar modelo_rf.pkl
python supervisado.py

python app.py
```
Abre http://127.0.0.1:5000

> Nota: el .pkl incluido se generó con scikit-learn 1.7.2. Si usas otra versión (por ejemplo con Python 3.14),
> ejecuta `python supervisado.py` para regenerarlo con la tuya.

---

## Propuestas de práctica (retos sugeridos)

Para llevar esta plantilla hacia un flujo completo de **Aprendizaje No Supervisado**, intenta implementar los siguientes retos:

1. **Sustituir por un modelo de clustering:** reemplaza el entrenamiento supervisado actual por un algoritmo no supervisado (por ejemplo, *K-Means* con 3 clústeres) entrenado únicamente con las 4 medidas del dataset Iris, sin utilizar las etiquetas.
2. **Adaptar `/predecir` a clústeres:** modifica la respuesta del endpoint y la interfaz web para devolver el número de clúster asignado y la distancia al centroide más cercano en lugar de probabilidades de clases supervisadas.
3. **Visualizar los centroides:** agrega una sección en la vista principal donde se muestren las medidas promedio (centroides) que caracterizan a cada clúster generado por el modelo.
4. **Comparación conceptual:** incluye en la interfaz o en la documentación una breve tabla que contraste cómo se agruparon las flores de manera no supervisada frente a las tres especies conocidas de Iris.

---

> [← Volver al índice del repositorio](../README.md)
