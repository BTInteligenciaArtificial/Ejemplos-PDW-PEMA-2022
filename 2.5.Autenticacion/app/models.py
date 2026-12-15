# UserMixin es una clase que proporciona funciones y atributos
# extra a nuestro Usuario activo
from flask_login import UserMixin

# Definimos la clase y recibimos como parametros sus datos
# escenciales para su instanciacion: id, username y password
class User(UserMixin):
    def __init__(self, id, username, password):
        self.id = id
        self.username = username
        self.password = password
