from flask import Flask

# Importamos las instancias de los blueprints
from blueprints.users import users_bp
from blueprints.products import products_bp

app = Flask(__name__)

# Registramos cada blueprint usando la funcion "register_blueprint()"
app.register_blueprint(users_bp, url_prefix="/users")
app.register_blueprint(products_bp, url_prefix="/products")

# Definimos la ruta base "index"
@app.route("/")
def index():
    return "<h1>Index</h1>"

if __name__ == "__main__":
    app.run(debug=True)
