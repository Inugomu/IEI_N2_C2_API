from prettytable import PrettyTable, HRuleStyle
from negocio import (
    get_todos,
    get_todo_by_id,
    post_todos,
    update_todo,
    delete_todo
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


def _solicitar_booleano(mensaje):
    while True:
        opcion = input(mensaje).strip().lower()
        if opcion in ('s', 'si', 'sí', '1'):
            return True
        if opcion in ('n', 'no', '0'):
            return False
        print('Ingrese S o N.')


def _solicitar_id_todo():
    while True:
        id_todo = _solicitar_entero('Ingrese ID de la tarea [1-200]: ')
        if 1 <= id_todo <= 200:
            return id_todo
        print('El ID de la tarea debe estar entre 1 y 200.')


def obtener_todos():
    tabla_todos = PrettyTable(hrules=HRuleStyle.ALL)
    tabla_todos = get_todos(tabla_todos)

    if len(tabla_todos.rows) > 0:
        print(tabla_todos)


def obtener_todo_por_id():
    id_todo = _solicitar_id_todo()
    todo = get_todo_by_id(id_todo)
    if todo is None:
        return

    tabla_todo = PrettyTable(hrules=HRuleStyle.ALL)
    tabla_todo.field_names = ['Id', 'Id Usuario', 'Título', 'Completado']
    estado = 'Sí' if todo['completed'] else 'No'
    tabla_todo.add_row([todo['id'], todo['userId'], todo['title'], estado])
    print(tabla_todo)


def crear_todo():
    id_usuario = _solicitar_entero('Ingrese ID de usuario [1-10]: ')
    titulo = _solicitar_texto('Título de la tarea: ')
    completado = _solicitar_booleano('¿Está completada? [S/N]: ')

    post_todos(id_usuario, titulo, completado)


def actualizar_todo():
    id_todo = _solicitar_id_todo()
    id_usuario = _solicitar_entero('Ingrese ID de usuario [1-10]: ')
    titulo = _solicitar_texto('Nuevo título de la tarea: ')
    completado = _solicitar_booleano('¿Está completada? [S/N]: ')

    update_todo(id_todo, id_usuario, titulo, completado)


def eliminar_todo():
    id_todo = _solicitar_id_todo()
    delete_todo(id_todo)