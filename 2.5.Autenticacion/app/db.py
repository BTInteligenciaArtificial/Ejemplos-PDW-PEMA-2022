import psycopg2

#Current_app: Sirve para referenciar a la aplicacion actualmente activa
# y obtener todos sus metodos y atributos

# g: Es un diccionario global perteneciente a flask. Nos sirve para
# guardar datos de manera global durante toda la ejecución de nuestra app.
from flask import current_app, g

def get_conn():
    # Comprobamos si existe una conexion ya previamente creada dentro
    # de nuestro diccionaro global (g)
    if 'db' not in g:
        # Si no existe, generamos esa conexion y la guardamos dentro del
        # diccionario 'g' con la clave 'db'
        # IMPORTANTE: Recordando usar las configuraciones de entorno
        # para obtener los parametros para la conexion
        g.db = psycopg2.connect(
            host=current_app.config['DB_HOST'],
            user=current_app.config['DB_USER'],
            password=current_app.config['DB_PASSWORD'],
            dbname=current_app.config['DB_NAME']
        )

    # Retornamos la conexion guardada dentro de 'g'.
    return g.db

# Esta funcion se encargara de cerrar la funcion
# IMPORTANTE: El parametro 'e' es obligatorio ya que nos sirve para el control de excepciones internas que se puedan producir mas adelante.
def close_db(e=None):
    # Eliminamos la conexion del diccionario y la guardamos en nuestra variable 'db'
    db = g.pop('db', None)

    # Si 'db' no es None, entonces significa que guarda una conexion, entonces, la cerramos
    if db is not None:
        db.close()
