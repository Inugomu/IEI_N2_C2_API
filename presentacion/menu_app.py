from auxiliares import (
    menu_principal, 
    menu_posts, 
    menu_comments, 
    menu_albums, 
    menu_photos, 
    menu_todos, 
    menu_users,
    nombre_app
)

from negocio import obtener_posts
from presentacion.presentacion_posts import nuevo_post

def cargar_menu_principal():
    print(nombre_app)
    print(f'{'=' * len(nombre_app)}\n')

    while True:
        for numero,opcion in menu_principal.items():
            print(f'[{numero}] {opcion}')

        opcion_principal = input(f'\nSeleccione su opción [0-{len(menu_principal)-1}]: ')

        match opcion_principal:
            case '1':
                cargar_sub_menu(menu_posts)
            case '2':
                cargar_sub_menu(menu_comments)
            case '3':
                cargar_sub_menu(menu_albums)
            case '4':
                cargar_sub_menu(menu_photos)
            case '5':
                cargar_sub_menu(menu_todos)
            case '6':
                cargar_sub_menu(menu_users)
            case '0':
                print('Saliendo de la app...\n')
                break
            case _:
                print('Opción ingresada NO corresponde...\nIngrese nuevamente.\n')

def cargar_sub_menu(sub_menu):
    while True:
        for numero,opcion in sub_menu.items():
            print(f'[{numero}] {opcion}')
    
        opcion_submenu = input(f'\nSeleccione su opción [0-{len(sub_menu)-1}]: ')

        match opcion_submenu:
            case '1':
                obtener_posts()
            case '2':
                nuevo_post()
            case '3':
                pass
            case '4':
                pass
            case '0':
                print('Volviendo al menú principal...\n')
                break
            case _:
                print('Opción ingresada NO corresponde...\nIngrese nuevamente.\n')