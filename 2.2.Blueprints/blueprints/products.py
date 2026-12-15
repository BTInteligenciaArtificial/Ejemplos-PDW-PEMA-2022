# Importación de la librería "Blueprint" para la instanciación de estos.
from flask import Blueprint, render_template

# Creación de un nuevo objeto blueprint llamado "products"
products_bp = Blueprint("products", __name__)

# Definición de la ruta principal de "products".
# Este endpoint se ejecuta cada que escribimos "/products" en nuestro navegador.
@products_bp.route("/")
def index():
    # Renderizamos el template correspondiente al "IndexProducts.html"
    return render_template("productsBP/indexProducts.html")

# Definición de la subruta de "products".
# Este endpoint se visita utilizando "/products/products/" en nuestro navegador
@products_bp.route("/products")
def products():
    # Renderizamos el template correspondiente al "Products.html"
    return render_template("productsBP/products.html")
