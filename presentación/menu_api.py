"""Menús para seleccionar grupos de datos y operaciones de JSONPlaceholder."""

from requests import exceptions

from auxiliares import grupos
from presentación.presentacion_posts import (
    obtener_posts,
    obtener_post_por_id,
    crear_post,
    actualizar_post,
    eliminar_post
)
from presentación.presentacion_comments import (
    obtener_comments,
    obtener_comment_por_id,
    crear_comment,
    actualizar_comment,
    eliminar_comment
)
from presentación.presentacion_albums import (
    obtener_albums,
    obtener_album_por_id,
    crear_album,
    actualizar_album,
    eliminar_album
)
from presentación.presentacion_photos import (
    obtener_photos,
    obtener_photo_por_id,
    crear_photo,
    actualizar_photo,
    eliminar_photo
)
from presentación.presentacion_todos import (
    obtener_todos,
    obtener_todo_por_id,
    crear_todo,
    actualizar_todo,
    eliminar_todo
)
from presentación.presentacion_users import (
    obtener_users,
    obtener_user_por_id,
    crear_user,
    actualizar_user,
    eliminar_user
)


def _ejecutar_operacion(operacion):
    """Ejecuta una operación y controla los fallos de conexión con la API."""
    try:
        operacion()
    except exceptions.Timeout:
        print("La API tardó demasiado en responder. Intente nuevamente.")
    except exceptions.ConnectionError:
        print("No se pudo conectar con la API. Revise su conexión a internet.")
    except exceptions.RequestException:
        print("Hubo un problema al comunicarse con la API. Intente nuevamente.")


def _mostrar_submenu(grupo, acciones):
    """Muestra las operaciones de un grupo y ejecuta la elegida hasta regresar."""
    while True:
        print(f"\n=== Operaciones de {grupo} ===")
        for opcion, (nombre, _) in acciones.items():
            print(f"{opcion}. {nombre}")
        print("6. Regresar al menú principal")

        seleccion = input("Seleccione una operación [1-6]: ").strip()
        if seleccion == "6":
            return
        if seleccion in acciones:
            _ejecutar_operacion(acciones[seleccion][1])
        else:
            print("Opción no válida. Intente nuevamente.")


def menu_posts():
    """Solicita y ejecuta una operación CRUD para el grupo posts."""
    _mostrar_submenu("posts", {
        "1": ("Consultar todos los posts (GET)", obtener_posts),
        "2": ("Consultar post por ID (GET)", obtener_post_por_id),
        "3": ("Crear post (POST)", crear_post),
        "4": ("Actualizar post (PUT)", actualizar_post),
        "5": ("Eliminar post (DELETE)", eliminar_post),
    })


def menu_comments():
    """Solicita y ejecuta una operación CRUD para el grupo comments."""
    _mostrar_submenu("comments", {
        "1": ("Consultar todos los comments (GET)", obtener_comments),
        "2": ("Consultar comment por ID (GET)", obtener_comment_por_id),
        "3": ("Crear comment (POST)", crear_comment),
        "4": ("Actualizar comment (PUT)", actualizar_comment),
        "5": ("Eliminar comment (DELETE)", eliminar_comment),
    })


def menu_albums():
    """Solicita y ejecuta una operación CRUD para el grupo albums."""
    _mostrar_submenu("albums", {
        "1": ("Consultar todos los albums (GET)", obtener_albums),
        "2": ("Consultar album por ID (GET)", obtener_album_por_id),
        "3": ("Crear album (POST)", crear_album),
        "4": ("Actualizar album (PUT)", actualizar_album),
        "5": ("Eliminar album (DELETE)", eliminar_album),
    })


def menu_photos():
    """Solicita y ejecuta una operación CRUD para el grupo photos."""
    _mostrar_submenu("photos", {
        "1": ("Consultar todas las photos (GET)", obtener_photos),
        "2": ("Consultar photo por ID (GET)", obtener_photo_por_id),
        "3": ("Crear photo (POST)", crear_photo),
        "4": ("Actualizar photo (PUT)", actualizar_photo),
        "5": ("Eliminar photo (DELETE)", eliminar_photo),
    })


def menu_todos():
    """Solicita y ejecuta una operación CRUD para el grupo todos."""
    _mostrar_submenu("todos", {
        "1": ("Consultar todos los todos (GET)", obtener_todos),
        "2": ("Consultar todo por ID (GET)", obtener_todo_por_id),
        "3": ("Crear todo (POST)", crear_todo),
        "4": ("Actualizar todo (PUT)", actualizar_todo),
        "5": ("Eliminar todo (DELETE)", eliminar_todo),
    })


def menu_users():
    """Solicita y ejecuta una operación CRUD para el grupo users."""
    _mostrar_submenu("users", {
        "1": ("Consultar todos los users (GET)", obtener_users),
        "2": ("Consultar user por ID (GET)", obtener_user_por_id),
        "3": ("Crear user (POST)", crear_user),
        "4": ("Actualizar user (PUT)", actualizar_user),
        "5": ("Eliminar user (DELETE)", eliminar_user),
    })


def menu_principal():
    """Muestra los grupos de datos y abre el submenú elegido hasta salir."""
    submenus = {
        "posts": menu_posts,
        "comments": menu_comments,
        "albums": menu_albums,
        "photos": menu_photos,
        "todos": menu_todos,
        "users": menu_users,
    }

    while True:
        print("\n=== Menú principal ===")
        for opcion, grupo in grupos.items():
            print(f"{opcion}. {grupo}")
        print("7. Salir")

        seleccion = input("Seleccione el grupo de datos [1-7]: ").strip()
        if seleccion == "7":
            print("Aplicación finalizada.")
            return
        if seleccion in grupos:
            grupo = grupos[seleccion]
            print(f"Grupo seleccionado: {grupo}")
            submenus[grupo]()
        else:
            print("Opción no válida. Intente nuevamente.")
