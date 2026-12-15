# Declaracion de la libreria de Flask y obteniendo la funcion get_conn() del paquete "connect.py"
from flask import Flask, render_template, request, redirect
from connect import get_conn

# Creando objeto que representa a la aplicación
app = Flask(__name__)

# Definiendo ruta principal: Index
@app.route("/")
def index():
    # Generando objeto de la conexión y el cursor de la BD para interactuar con ella.
    conn = get_conn()
    cursor = conn.cursor()

    # Ejecutando una consulta para obtener todos los registros de la tabla "Usuarios"
    cursor.execute("SELECT * FROM Usuarios")

    # Convirtiendo datos extraidos en el cursor a una tupla legible por el programa
    # Usando la función fetchall()
    datos = cursor.fetchall()

    #Cerramos la conexion
    conn.close()

    # Renderizamos (mostramos) la plantilla HTML "mostrarDatos" y le enviamos los datos extraidos como variable.
    return render_template("mostrarDatos.html", registros=datos)

# Creamos la ruta nueva para el formulario, estableciendo el POST como metodo HTTP como protocolo
@app.route("/formulario", methods=["GET", "POST"])
def formulario():
    # Comprobamos si se utilizó el metodo POST antes de ejecutar, de lo contrario ese codigo se estaría
    # ejecutando de manera constante cada que llamamos a esa ruta sin necesidad de enviar el formulario.
    if request.method == "POST":

        # Definimos los valores a utilizar, obteniendolos del formulario ya definido en el HTML.
        # El parámetro que va en el método get() es el atributo "name" declarado en el <input>.
        # IMPORTANTE: Asegúrate de tener importado el módulo “request” del paquete ”flask” en la parte
        # superior
        seleccion = request.form.get("opciones")
        nombre = request.form.get("nombre")
        email = request.form.get("email")
        password = request.form.get("password")

        # Obtenemos la conexión y el cursor de la base de datos
        conn = get_conn()
        cursor = conn.cursor()

        # Utilizamos un match-case para ejecutar una de las operaciones dependiendo de la selección
        # NOTA: El match-case existe en Python solo a partir de la versión 3.10
        match seleccion:
            case "create":
                # Insertamos dentro de la base de datos el contenido ingresado por el usuario.
                cursor.execute(
                    "INSERT INTO usuarios (nombre, email, password) VALUES (%s,%s,%s)",
                    (nombre, email, password),
                )

            case "delete":
                # Eliminamos de la base de datos el contenido ingresado por el usuario.
                cursor.execute(
                    "DELETE FROM usuarios WHERE nombre = (%s) AND email = (%s) AND password=(%s)",
                    (nombre, email, password),
                )

            case "update":
                # Actualizamos el email y contraseña del usuario con el nombre ingresado
                cursor.execute(
                    "UPDATE usuarios SET email = (%s), password = (%s) WHERE nombre = (%s)",
                    (email, password, nombre),
                )

        # Enviamos los cambios a la base de datos usando la funcion commit()
        # IMPORTANTE: A su vez cerramos la base de datos
        conn.commit()
        conn.close()

        # OPCIONAL: Redireccionamos a la pagina inicial (index) para visualizar los datos
        # NOTA: La funcion redirect() toma como parámetro la ruta establecida en flask,
        # no el nombre del documento.
        return redirect("/")
    return render_template("formulario.html")

# Ejecutamos el programa de flask
if __name__ == "__main__":
    app.run(debug=True)
