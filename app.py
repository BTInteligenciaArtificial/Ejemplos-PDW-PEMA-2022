from flask import Flask, render_template, request
from datetime import datetime  # Importamos para obtener la fecha

app = Flask(__name__)

@app.route("/")
def hello_world():
    # Antes: return "<h1>¡Hola! Flask está funcionando correctamente.</h1>"
    # Ahora usamos render_template para buscar 'index.html'
    # dentro de la carpeta 'templates'.
    return render_template("index.html")

# Le decimos a Flask que esta ruta acepta peticiones GET (por defecto) y POST
@app.route("/formularios", methods=["GET", "POST"])
def formulario_de_saludo():
    # Inicializamos la variable que contendrá el mensaje de bienvenida
    mensaje_bienvenida = None

    # 1. VERIFICAR EL MÉTODO DE LA PETICIÓN
    if request.method == "POST":
        # 2. Si es POST, significa que el usuario ha enviado el formulario

        # Obtenemos el valor del campo 'nombre_usuario' del formulario
        # El .get() previene errores si el campo está vacío
        nombre_ingresado = request.form.get("nombre_usuario")

        if nombre_ingresado:
            mensaje_bienvenida = (f"¡Hola, {nombre_ingresado}! Tus datos han sido procesados.")
        else:
            mensaje_bienvenida = "Por favor, ingresa un nombre."

    # Esta parte se ejecuta en ambas peticiones (GET y POST)
    fecha_actual = datetime.now().strftime("%d-%m-%Y %H:%M:%S")

    # 3. Renderizar la plantilla, pasando el mensaje y la fecha.
    return render_template(
        "formularios.html", mensaje=mensaje_bienvenida, fecha=fecha_actual
    )