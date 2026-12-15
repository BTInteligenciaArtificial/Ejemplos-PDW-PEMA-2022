# Importamos funcion load_dotenv() de la libreria python-dotenv
# Importamos libreria "os" para obtener los valores de las
# variables de entorno declaradas
from dotenv import load_dotenv
import os

# Cargamos en el documento los valores definidos de las
# variables de entorno en el documento .env
load_dotenv()

# Definimos una clase para cargar los valores por default de la configuración
class Config:
    # Obtenemos los valores de cada variable de entorno usando la funcion getenv()

    # IMPORTANTE: La variable FLASK_DEBUG se debe comparar con un operador logico
    # para obtener un booleano que sirva como parametro en la configuracion de flask
    FLASK_DEBUG = os.getenv("FLASK_DEBUG").lower() == "true"

    # Obtenemos los valores predefinidos de los datos necesarios
    # para cargar la base de datos
    DB_HOST = os.getenv("DB_HOST")
    DB_USER = os.getenv("DB_USER")
    DB_PASSWORD = os.getenv("DB_PASSWORD")
    DB_NAME = os.getenv("DB_NAME")
