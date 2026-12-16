from flask import Blueprint, request, jsonify

api_bp = Blueprint('api_errores', __name__)

@api_bp.route('/calcular/division', methods=['POST'])
def dividir_numeros():
    try:
        # --- ZONA DE RIESGO ---
        # Todo lo que ocurra aquí dentro está vigilado.
        data = request.get_json()

        # 1. CONTROL DE ERROR LÓGICO (Validación explícita)
        # Verificamos si el cliente envió los datos necesarios.
        if not data or 'dividendo' not in data or 'divisor' not in data:
            # Nosotros decidimos parar aquí. Es culpa del cliente.
            return jsonify({"error": "Faltan datos. Se requiere dividendo y divisor."}), 400
        num1 = data['dividendo']
        num2 = data['divisor']
        # Operación matemática (Aquí podría ocurrir una excepción matemática)
        resultado = num1 / num2

        return jsonify({"resultado": resultado}), 200

    except ZeroDivisionError:
        # 2. EXCEPCIÓN ESPECÍFICA (Conocida)
        # Python intentó dividir por cero y lanzó una alerta. La atrapamos aquí.
        # Aunque es una excepción técnica, semánticamente es un error del cliente (input inválido).
        return jsonify({"error": "Matemáticamente imposible dividir por cero."}), 400

    except TypeError:
        # Atrapamos si enviaron texto en vez de números
        return jsonify({"error": "Los valores deben ser numéricos."}), 400
    except Exception as e:
        # 3. LA RED DE SEGURIDAD (Catch-All)
        # Si ocurre CUALQUIER otra cosa que no previmos (ej. memoria llena, error de sintaxis oculto),
        # caemos aquí. Esto evita que el servidor devuelva HTML o se cuelgue.

        # Es vital convertir el error 'e' a string para poder verlo en el JSON.
        return jsonify({
            "error_critico": "Ocurrió un error inesperado en el servidor.",
            "detalle_tecnico": str(e)
        }), 500