from flask import render_template, redirect, Blueprint, jsonify
from app.db import get_conn
from flask_login import login_required

products_bp = Blueprint('products', __name__)

@products_bp.route('/')
@login_required
def indexProducts():
    try:
        conn = get_conn()
        with conn.cursor() as cur:
            cur.execute('SELECT * FROM Products LIMIT 5')
            datos = cur.fetchall()
            cur.close()

    except Exception as e:
        return jsonify({"error": str(e)}), 500

    return render_template('products/indexProducts.html', datos=datos)
