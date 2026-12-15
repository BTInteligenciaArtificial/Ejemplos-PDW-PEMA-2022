from flask import Flask, render_template

# Importamos los blueprints creados
from app.blueprints.auth import auth_bp
from app.blueprints.products import products_bp

# Creamos la función para instanciar la aplicación junto con la
# declaración del parametro donde recibiremos la clase que lleva las configuraciones
def create_app(Config):
    # Instanciamos la aplicación
    app = Flask(__name__)

    # Definimos las configuraciones de nuestra aplicación
    app.config.from_object(Config)

    # Registramos nuestros blueprints
    app.register_blueprint(auth_bp, url_prefix="/auth")
    app.register_blueprint(products_bp, url_prefix="/products")

    # Creamos el endpoint base (index) de toda nuestra app
    @app.route("/")
    def index():
        return render_template("index.html")

    # Retornamos nuestro objeto de aplicacion para utilizarlo en otro modulo.
    return app
