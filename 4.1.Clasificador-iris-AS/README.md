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

## Requisitos
- **Python 3.11 – 3.14** (probado con Python 3.14; requiere `numpy>=2.3.4,<3` para contar con wheels precompilados en Python 3.14).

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

> Nota: el .pkl incluido se generó con scikit-learn 1.7.2. Si usas otra versión,
> ejecuta `python supervisado.py` para regenerarlo con la tuya.

---

## Propuestas de práctica (retos sugeridos)

Para practicar la integración entre Flask y Machine Learning supervisado, intenta agregar lo siguiente:

1. **Validación de entradas en `/predecir`:** verifica en el servidor que las cuatro medidas recibidas sean numéricas, no estén vacías y sean valores positivos válidos, respondiendo con un mensaje de error controlado si no cumplen.
2. **Historial de predicciones en la interfaz:** guarda y muestra en pantalla las últimas clasificaciones realizadas durante la sesión actual (medidas ingresadas, especie predicha y nivel de confianza).
3. **Botones de ejemplos rápidos:** incorpora en `templates/index.html` botones que rellenen automáticamente medidas típicas de *Setosa*, *Versicolor* y *Virginica* para probar el clasificador con un solo clic.
4. **Ficha informativa del modelo:** muestra en la página principal una breve descripción de cada especie y la exactitud (*accuracy*) obtenida al entrenar el modelo.

---

> [← Volver al índice del repositorio](../README.md)
