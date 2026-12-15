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
