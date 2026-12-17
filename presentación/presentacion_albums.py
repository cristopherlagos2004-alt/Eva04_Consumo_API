"""Interfaz de usuario para las operaciones disponibles sobre albums."""

from auxiliares import max_albums, max_users
from negocio import (
    get_albums,
    get_album_by_id,
    post_albums,
    update_album,
    delete_album
)
from presentación.entradas import solicitar_entero, solicitar_texto
from presentación.tablas import crear_tabla, mostrar_detalle, mostrar_listado


def _solicitar_id_album():
    """Solicita un ID de álbum dentro del rango disponible."""
    return solicitar_entero('Ingrese ID del álbum', 1, max_albums)


def _mostrar_album(album):
    """Muestra los campos de un álbum."""
    mostrar_detalle({
        'Id': album['id'],
        'Id Usuario': album['userId'],
        'Título': album['title']
    })


def obtener_albums():
    """Consulta los álbumes en negocio y los muestra en una tabla."""
    tabla_albums = get_albums(crear_tabla())
    mostrar_listado(tabla_albums)


def obtener_album_por_id():
    """Solicita un ID y muestra el álbum correspondiente."""
    id_album = _solicitar_id_album()
    album = get_album_by_id(id_album)
    if album is not None:
        _mostrar_album(album)


def crear_album():
    """Solicita los datos requeridos, crea un álbum y muestra el resultado."""
    id_usuario = solicitar_entero('Ingrese ID de usuario', 1, max_users)
    titulo = solicitar_texto('Título del álbum')

    album = post_albums(id_usuario, titulo)
    if album is not None:
        _mostrar_album(album)


def actualizar_album():
    """Solicita el ID y los datos nuevos de un álbum, y muestra el resultado."""
    id_album = _solicitar_id_album()
    id_usuario = solicitar_entero('Ingrese ID de usuario', 1, max_users)
    titulo = solicitar_texto('Nuevo título del álbum')

    album = update_album(id_album, id_usuario, titulo)
    if album is not None:
        _mostrar_album(album)


def eliminar_album():
    """Solicita el ID de un álbum y lo elimina."""
    id_album = _solicitar_id_album()
    delete_album(id_album)
