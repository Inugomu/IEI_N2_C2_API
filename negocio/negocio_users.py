import requests
from prettytable import PrettyTable
from auxiliares.urls import users_url


def _respuesta_exitosa(respuesta):
    return 200 <= respuesta.status_code < 300


def get_users(tabla: PrettyTable):
    try:
        respuesta = requests.get(users_url)
    except requests.RequestException:
        print('Error de conexión con la API.')
        return tabla

    if _respuesta_exitosa(respuesta) and respuesta.content:
        tabla.field_names = ['Id', 'Nombre', 'Usuario', 'Email', 'Ciudad', 'Teléfono', 'Sitio Web', 'Empresa']
        tabla.max_width = {
            'Id': 6,
            'Nombre': 20,
            'Usuario': 15,
            'Email': 24,
            'Ciudad': 16,
            'Teléfono': 18,
            'Sitio Web': 18,
            'Empresa': 20
        }
        for user in respuesta.json():
            ciudad = user.get('address', {}).get('city', '')
            empresa = user.get('company', {}).get('name', '')
            tabla.add_row([
                user['id'],
                user['name'],
                user['username'],
                user['email'],
                ciudad,
                user['phone'],
                user['website'],
                empresa
            ])
    elif _respuesta_exitosa(respuesta):
        print('La API no devolvió usuarios.')
    else:
        print('No se pudieron obtener los usuarios.')

    return tabla


def get_user_by_id(user_id):
    try:
        respuesta = requests.get(f'{users_url}/{user_id}')
    except requests.RequestException:
        print('Error de conexión con la API.')
        return None

    if _respuesta_exitosa(respuesta) and respuesta.content:
        return respuesta.json()
    if _respuesta_exitosa(respuesta):
        print(f'La API no devolvió el usuario {user_id}.')
    else:
        print(f'No se pudo obtener el usuario {user_id}.')

    return None


def post_users(name, username, email, street, city, phone, website, company_name):
    user = {
        'name': name,
        'username': username,
        'email': email,
        'address': {
            'street': street,
            'city': city
        },
        'phone': phone,
        'website': website,
        'company': {
            'name': company_name
        }
    }
    try:
        respuesta = requests.post(users_url, json=user)
    except requests.RequestException:
        print('Error de conexión con la API.')
        return

    if _respuesta_exitosa(respuesta):
        print('Usuario creado con éxito:')
        if respuesta.content:
            print(f'Info del usuario: {respuesta.json()}')
    else:
        print('No se pudo crear el usuario.')


def update_user(user_id, name, username, email, street, city, phone, website, company_name):
    user = {
        'name': name,
        'username': username,
        'email': email,
        'address': {
            'street': street,
            'city': city
        },
        'phone': phone,
        'website': website,
        'company': {
            'name': company_name
        }
    }
    try:
        respuesta = requests.put(f'{users_url}/{user_id}', json=user)
    except requests.RequestException:
        print('Error de conexión con la API.')
        return

    if _respuesta_exitosa(respuesta):
        print('Usuario actualizado con éxito:')
        if respuesta.content:
            print(f'Info del usuario: {respuesta.json()}')
    else:
        print('No se pudo actualizar el usuario.')


def delete_user(user_id):
    try:
        respuesta = requests.delete(f'{users_url}/{user_id}')
    except requests.RequestException:
        print('Error de conexión con la API.')
        return

    if _respuesta_exitosa(respuesta):
        print(f'Usuario {user_id} eliminado con éxito.')
    else:
        print('No se pudo eliminar el usuario.')