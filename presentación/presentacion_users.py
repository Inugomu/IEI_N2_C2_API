from prettytable import PrettyTable, HRuleStyle
from negocio import (
    get_users,
    get_user_by_id,
    post_users,
    update_user,
    delete_user
)


def _solicitar_entero(mensaje):
    while True:
        try:
            return int(input(mensaje))
        except ValueError:
            print('Ingrese un número entero válido.')


def _solicitar_texto(mensaje):
    while True:
        valor = input(mensaje).strip()
        if valor != '':
            return valor
        print('Este campo no puede quedar vacío.')


def _solicitar_id_user():
    while True:
        id_user = _solicitar_entero('Ingrese ID del usuario [1-10]: ')
        if 1 <= id_user <= 10:
            return id_user
        print('El ID del usuario debe estar entre 1 y 10.')


def obtener_users():
    tabla_users = PrettyTable(hrules=HRuleStyle.ALL)
    tabla_users = get_users(tabla_users)

    if len(tabla_users.rows) > 0:
        print(tabla_users)


def obtener_user_por_id():
    id_user = _solicitar_id_user()
    user = get_user_by_id(id_user)
    if user is None:
        return

    tabla_user = PrettyTable(hrules=HRuleStyle.ALL)
    tabla_user.field_names = ['Id', 'Nombre', 'Usuario', 'Email', 'Ciudad', 'Teléfono', 'Sitio Web', 'Empresa']
    ciudad = user.get('address', {}).get('city', '')
    empresa = user.get('company', {}).get('name', '')
    tabla_user.add_row([
        user['id'],
        user['name'],
        user['username'],
        user['email'],
        ciudad,
        user['phone'],
        user['website'],
        empresa
    ])
    print(tabla_user)


def crear_user():
    nombre = _solicitar_texto('Nombre completo: ')
    usuario = _solicitar_texto('Nombre de usuario: ')
    email = _solicitar_texto('Correo electrónico: ')
    calle = _solicitar_texto('Calle: ')
    ciudad = _solicitar_texto('Ciudad: ')
    telefono = _solicitar_texto('Teléfono: ')
    sitio_web = _solicitar_texto('Sitio web: ')
    empresa = _solicitar_texto('Empresa: ')

    post_users(nombre, usuario, email, calle, ciudad, telefono, sitio_web, empresa)


def actualizar_user():
    id_user = _solicitar_id_user()
    nombre = _solicitar_texto('Nuevo nombre completo: ')
    usuario = _solicitar_texto('Nuevo nombre de usuario: ')
    email = _solicitar_texto('Nuevo correo electrónico: ')
    calle = _solicitar_texto('Nueva calle: ')
    ciudad = _solicitar_texto('Nueva ciudad: ')
    telefono = _solicitar_texto('Nuevo teléfono: ')
    sitio_web = _solicitar_texto('Nuevo sitio web: ')
    empresa = _solicitar_texto('Nueva empresa: ')

    update_user(id_user, nombre, usuario, email, calle, ciudad, telefono, sitio_web, empresa)


def eliminar_user():
    id_user = _solicitar_id_user()
    delete_user(id_user)