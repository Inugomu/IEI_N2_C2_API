# Proyecto: API JSONPlaceholder

**Autora:** Antonella Tiare González Mancilla

Este proyecto consume [JSONPlaceholder](https://jsonplaceholder.typicode.com), una API pública de prueba, implementando las operaciones CRUD completas (`GET`, `POST`, `PUT`, `DELETE`) para todos sus recursos mediante una arquitectura organizada en capas.

---

## Ejecutar la aplicación

Se requiere Python y las dependencias `requests` y `prettytable`. Instalar con:

```bash
python -m pip install -r requirements.txt
```

Iniciar la aplicación desde la carpeta del proyecto:

```bash
python main.py
```

El menú principal permite gestionar los siguientes grupos de datos:

1. `posts`
2. `comments`
3. `albums`
4. `photos`
5. `todos`
6. `users`

---

## Operaciones disponibles por recurso

Al seleccionar cualquiera de los 6 recursos, se despliega su submenú con las siguientes opciones:

| Opción | Método HTTP | Operación |
| --- | --- | --- |
| 1 | GET | Consulta y muestra todos los registros del recurso. |
| 2 | GET | Solicita un ID validado dentro del rango disponible y muestra ese registro. |
| 3 | POST | Solicita los datos requeridos y crea un nuevo registro de prueba. |
| 4 | PUT | Solicita el ID y los nuevos datos para actualizar un registro existente. |
| 5 | DELETE | Solicita el ID y elimina el registro indicado. |
| 6 | — | Regresa al menú principal. |

---

## Estructura del proyecto

| Carpeta / Archivo | Responsabilidad |
| --- | --- |
| `auxiliares/urls.py` | Define las URLs base de los recursos de la API. |
| `auxiliares/menus.py` | Define las opciones numéricas del menú principal. |
| `negocio/` | Envía las solicitudes HTTP (`GET`, `POST`, `PUT`, `DELETE`), valida códigos `2xx`, maneja errores de conexión y formatea los datos. |
| `presentación/` | Gestiona los menús, solicita los datos al usuario, valida entradas y rangos de ID, y muestra las tablas en consola. |
| `main.py` | Punto de entrada de la aplicación. |
| `requirements.txt` | Dependencias necesarias (`requests` y `prettytable`). |

---

## Lista de verificación

- [x] Todos los grupos se pueden seleccionar desde el menú principal.
- [x] Cada submenú ofrece GET (todos), GET por ID, POST, PUT y DELETE.
- [x] GET muestra los campos propios de cada recurso.
- [x] GET por ID solicita y valida el ID y muestra el objeto correspondiente.
- [x] POST envía un cuerpo JSON con los campos requeridos (incluyendo booleanos y objetos anidados).
- [x] PUT y DELETE usan el ID del recurso en la URL.
- [x] Los IDs, campos vacíos y errores de conexión se validan antes y durante cada solicitud.
- [x] Se acepta cualquier respuesta HTTP `2xx` como exitosa.