# Importamos la libreria para la conexion a Postgre
import psycopg2

# Definimos la función para obtener la conexión
def get_conn():

    # IMPORTANTE: Generamos la conexión colocando los parametros necesarios segun nuestra DB
    conn = psycopg2.connect(
        host="localhost",
        user="postgres",
        password="1234",  # Es la contraseña colocada al instalar PostgreSQL
        dbname="registros",
    )

    # Retornamos la conexión
    return conn
