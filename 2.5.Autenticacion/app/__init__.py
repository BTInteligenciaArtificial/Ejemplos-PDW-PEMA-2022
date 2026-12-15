from flask import Flask
# Importamos los blueprints (aun no los definimos)
from app.blueprints.products import products_bp
from app.blueprints.auth import auth_bp

# Importamos las funciones de nuestra base de datos
from app.db import close_db, get_conn
from app.extensions import login_manager

# Imporamos el modelo para representar al usuario
from app.models import User

def create_app(Config):
    app = Flask(__name__)

    # Definimos la configuración de usuario y registramos los blueprints
    app.config.from_object(Config)
    app.register_blueprint(products_bp, url_prefix='/products')
    app.register_blueprint(auth_bp, url_prefix='/auth')

    # Definimos la función teardown para cerrar la conexion a la base de datos
    # Pasamos como parametro la funcion close_db()
    app.teardown_appcontext(close_db)

    # Inicializamos nuestro login manager pasando como parametro nuestra 'app'
    login_manager.init_app(app)
    # Definimos cual será la vista de nuestro login en formato: blueprint + endpoint
    login_manager.login_view = 'auth.login'

    # Usamos el decorador 'user_loader' para especificar a nuestro LoginManager que base utilizara para cargar cada usuario en cada peticion
    @login_manager.user_loader
    def load_user(user_id):
        try:
            conn = get_conn()
            with conn.cursor() as cursor:
                # Obtenemos al usuario segun la ID de nuestro parametro.
                cursor.execute('SELECT * FROM users WHERE user_id = %s', (user_id,))
                u = cursor.fetchone()
                if u:
                    # Retornamos al objeto 'User' usando los datos
                    # extraidos de nuestra consulta
                    return User(id=u[0], username=u[1], password=u[2])
                else:
                    return None
        except Exception as e:
            return None

    @app.route('/')
    def index():
        return '<h1>Index</h1>'

    return app
