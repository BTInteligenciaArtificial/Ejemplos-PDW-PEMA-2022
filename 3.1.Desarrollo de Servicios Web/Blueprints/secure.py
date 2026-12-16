from flask import Blueprint, request, jsonify

secure_bp = Blueprint('secure', __name__)

# Base de datos simulada
productos = ["Laptop", "Mouse", "Teclado"]

@secure_bp.route('/borrar-producto/<int:index>', methods=['DELETE'])
def borrar_seguro(index):
    # --- 1. SEGURIDAD (Authentication) ---
    token = request.headers.get('Authorization')

    # Simulamos que la clave correcta es "12345"
    if token != "12345":
        return jsonify({"error": "No autorizado. Necesitas el token."}), 401

    # --- 2. MANEJO DE EXCEPCIONES (Exception Handling) ---
    try:
        # Intentamos borrar por índice (esto falla si el índice no existe)
        producto_eliminado = productos.pop(index)

        return jsonify({
            "mensaje": f"Se eliminó: {producto_eliminado}",
            "restantes": productos
        }), 200

    except IndexError:
        # Si el usuario pide borrar el índice 50 y solo hay 3 items
        return jsonify({"error": "El producto no existe (Índice fuera de rango)"}), 404

    except Exception as e:
        # Cualquier otro error imprevisto
        return jsonify({"error_servidor": str(e)}), 500