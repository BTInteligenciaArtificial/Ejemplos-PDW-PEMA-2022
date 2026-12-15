from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.datasets import load_iris
import pickle

# Cargar datos
iris = load_iris()
X_train, X_test, y_train, y_test = train_test_split(
    iris.data, iris.target, test_size=0.40, random_state=42)

# Crear y entrenar el modelo
modelo_rf = RandomForestClassifier(n_estimators=67, random_state=42)
modelo_rf.fit(X_train, y_train)

# Predecir y evaluar
precision = modelo_rf.score(X_test, y_test)
print(f"Precisión Random Forest: {precision:.2%}")

# Guardar el modelo.pkl
with open("modelo_rf.pkl", "wb") as archivo:
    pickle.dump(modelo_rf, archivo)
print("Modelo guardado con Pickle")
