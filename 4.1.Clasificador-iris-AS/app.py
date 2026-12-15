from flask import Flask, render_template, request, jsonify
import pickle
import numpy as np

app = Flask(__name__)

# El modelo se carga UNA sola vez, al arrancar el servidor
with open("modelo_rf.pkl", "rb") as f:
    modelo = pickle.load(f)

CLASES = ["Setosa", "Versicolor", "Virginica"]
FEATURES = ["Sepal Length", "Sepal Width", "Petal Length", "Petal Width"]


@app.route("/")
def index():
    return render_template("index.html", features=FEATURES, clases=CLASES)


@app.route("/predecir", methods=["POST"])
def predecir():
    datos = [float(request.form[f"f{i}"]) for i in range(4)]
    entrada = np.array([datos])
    prediccion = int(modelo.predict(entrada)[0])
    probabilidades = modelo.predict_proba(entrada)[0].tolist()
    return jsonify(
        clase=CLASES[prediccion],
        probabilidades={CLASES[i]: round(p * 100, 2) for i, p in enumerate(probabilidades)},
    )


if __name__ == "__main__":
    app.run(debug=True)
