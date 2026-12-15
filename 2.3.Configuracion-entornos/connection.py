import psycopg2

# Importamos el current_app, un objeto que representa a nuestra app
from flask import current_app

def connect():
    conn = psycopg2.connect(
        # Usamos el diccionario "config" para obtener cada valor definido
        # en nuestras variables de entorno
        host=current_app.config["DB_HOST"],
        user=current_app.config["DB_USER"],
        password=current_app.config["DB_PASSWORD"],
        dbname=current_app.config["DB_NAME"],
    )
    return conn
