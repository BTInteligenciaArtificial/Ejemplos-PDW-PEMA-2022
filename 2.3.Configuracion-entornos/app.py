from flask import Flask, render_template

# Importamos la clase "Config" creada en el documento "config.py"
from config import Config
from connection import connect

app = Flask(__name__)

# Definimos la configuracion base de nuestra app usando la funcion from_object()
# del objeto "config" que pertenece a la clase "app".
app.config.from_object(Config)

@app.route("/")
def index():

    with connect() as conn:
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM usuarios")
        data = cursor.fetchall()

    return render_template("index.html", data=data)

if __name__ == "__main__":
    app.run()
