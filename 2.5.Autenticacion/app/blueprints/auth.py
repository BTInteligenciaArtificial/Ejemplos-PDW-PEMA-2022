from flask import Blueprint, render_template, redirect, request, jsonify, flash, url_for

# Importamos las funciones para iniciar sesion y cerrarla
from flask_login import login_user, logout_user

# Obtenemos las funciones para hashear nuestra contraseña
from werkzeug.security import check_password_hash, generate_password_hash

# Importamos a la clase para instanciar al usuario
from app.models import User
from app.db import get_conn

auth_bp = Blueprint('auth',__name__)

# Redirigimos en caso de colocar como ruta: /auth
@auth_bp.route('/')
def indexAuth():
    return redirect('/auth/login')

@auth_bp.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        # Obtenemos los datos ingresados por el usuario
        username = request.form['username']
        password = request.form['password']

        try:
            conn = get_conn()

            with conn.cursor() as cursor:
                # Obtenemos al usuario ingresado junto a su contraseña
                cursor.execute('SELECT * FROM users WHERE username=%s', (username,))
                u = cursor.fetchone()
                if u:
                    # Instanciamos al usuario
                    user_logged = User(id=u[0], username=u[1], password=u[2])

                    # Revisamos si la contraseña ingresada es correcta
                    if check_password_hash(user_logged.password, password):
                        # Creamos la cookie usando el objeto del usuario
                        login_user(user_logged)
                        return redirect('/products')
                    else:
                        flash('Contraseña Incorrecta')
                else:
                    flash('Usuario no encontrado')
        except Exception as e:
            return jsonify({'error': str(e)})

    return render_template('auth/login.html')

@auth_bp.route('/register', methods=['GET','POST'])
def register():
    if request.method == 'POST':
        # Obtenemos el usuario y contraseña del usuario
        username = request.form['username']
        password = request.form['password']

        # Hasheamos la contraseña ingresada para introducirla a la base de datos
        hashed_password = generate_password_hash(password)
        try:
            conn = get_conn()
            with conn.cursor() as cursor:
                # Obtenemos al usuario de la base de datos para ver si existe
                cursor.execute('SELECT username FROM users WHERE username=(%s)',
                               (username,))
                user = cursor.fetchone()
                if user is None:
                    # Insertamos al usuario junto a su contraseña hasheada a la base de datos
                    cursor.execute('INSERT INTO users(username, password) VALUES (%s,%s)',
                                   (username, hashed_password))
                    conn.commit()
                    # Informamos del registro exitoso y redireccionamos para iniciar sesion
                    flash('Inicio de sesion exitoso')
                    return redirect(url_for('auth.login'))
                else:
                    flash('Usuario existente')
        except Exception as e:
            return jsonify({'error': str(e)})

    return render_template('auth/register.html')

@auth_bp.route('/logout')
def logout():
    logout_user()
    flash('Has cerrado sesion')
    return redirect(url_for('auth.login'))
