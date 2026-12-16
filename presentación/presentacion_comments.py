from prettytable import PrettyTable, HRuleStyle
from negocio import (
    get_comments,
    get_comment_by_id,
    post_comments,
    update_comment,
    delete_comment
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


def _solicitar_id_comment():
    while True:
        id_comment = _solicitar_entero('Ingrese ID del comentario [1-500]: ')
        if 1 <= id_comment <= 500:
            return id_comment
        print('El ID del comentario debe estar entre 1 y 500.')


def obtener_comments():
    tabla_comments = PrettyTable(hrules=HRuleStyle.ALL)
    tabla_comments = get_comments(tabla_comments)

    if len(tabla_comments.rows) > 0:
        print(tabla_comments)


def obtener_comment_por_id():
    id_comment = _solicitar_id_comment()
    comment = get_comment_by_id(id_comment)
    if comment is None:
        return

    tabla_comment = PrettyTable(hrules=HRuleStyle.ALL)
    tabla_comment.field_names = ['Id', 'Id Post', 'Nombre', 'Email', 'Comentario']
    tabla_comment.add_row([comment['id'], comment['postId'], comment['name'], comment['email'], comment['body']])
    print(tabla_comment)


def crear_comment():
    id_post = _solicitar_entero('Ingrese ID de la publicación [1-100]: ')
    nombre = _solicitar_texto('Nombre del autor: ')
    email = _solicitar_texto('Correo electrónico: ')
    contenido = _solicitar_texto('Contenido del comentario: ')

    post_comments(id_post, nombre, email, contenido)


def actualizar_comment():
    id_comment = _solicitar_id_comment()
    id_post = _solicitar_entero('Ingrese ID de la publicación [1-100]: ')
    nombre = _solicitar_texto('Nuevo nombre del autor: ')
    email = _solicitar_texto('Nuevo correo electrónico: ')
    contenido = _solicitar_texto('Nuevo contenido del comentario: ')

    update_comment(id_comment, id_post, nombre, email, contenido)


def eliminar_comment():
    id_comment = _solicitar_id_comment()
    delete_comment(id_comment)