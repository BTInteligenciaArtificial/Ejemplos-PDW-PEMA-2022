from flask import Blueprint, render_template

# Instanciación del Blueprint (users)
users_bp = Blueprint("users", __name__)

# Definimos el endpoint base de este blueprint con la ruta: "/users"
@users_bp.route("/")
def index():
    # Renderizamos la plantilla "indexUsers"
    return render_template("usersBP/indexUsers.html")

# Definimos el segundo endpoint de este blueprint con la ruta: "/users/users"
@users_bp.route("/users")
def users():
    # Renderizamos la plantilla "Users"
    return render_template("usersBP/users.html")
