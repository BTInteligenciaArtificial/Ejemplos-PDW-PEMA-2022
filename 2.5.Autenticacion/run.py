# Importamos la funcion create_app() de nuestra carpeta /app
# NOTA: Al estar dentro del archivo __init__ no necesitamos
# hacer referencia a él ya que es un constructor
from app import create_app

# Importamos las configuraciones del sistema
from config import Config

app = create_app(Config)

if __name__ == "__main__":
    app.run()
