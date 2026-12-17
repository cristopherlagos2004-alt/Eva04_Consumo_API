"""Interfaz de usuario para las operaciones disponibles sobre photos."""

from auxiliares import max_albums, max_photos
from negocio import (
    get_photos,
    get_photo_by_id,
    post_photos,
    update_photo,
    delete_photo
)
from presentación.entradas import solicitar_entero, solicitar_texto, solicitar_url
from presentación.tablas import crear_tabla, mostrar_detalle, mostrar_listado


def _solicitar_id_photo():
    """Solicita un ID de foto dentro del rango disponible."""
    return solicitar_entero('Ingrese ID de la foto', 1, max_photos)


def _mostrar_photo(photo):
    """Muestra los campos de una foto."""
    mostrar_detalle({
        'Id': photo['id'],
        'Id Álbum': photo['albumId'],
        'Título': photo['title'],
        'URL': photo['url'],
        'URL Miniatura': photo['thumbnailUrl']
    })


def obtener_photos():
    """Consulta las fotos en negocio y las muestra en una tabla."""
    tabla_photos = get_photos(crear_tabla())
    mostrar_listado(tabla_photos)


def obtener_photo_por_id():
    """Solicita un ID y muestra la foto correspondiente."""
    id_photo = _solicitar_id_photo()
    photo = get_photo_by_id(id_photo)
    if photo is not None:
        _mostrar_photo(photo)


def crear_photo():
    """Solicita los datos requeridos, crea una foto y muestra el resultado."""
    id_album = solicitar_entero('Ingrese ID del álbum', 1, max_albums)
    titulo = solicitar_texto('Título de la foto')
    url = solicitar_url('URL de la foto')
    url_miniatura = solicitar_url('URL de la miniatura')

    photo = post_photos(id_album, titulo, url, url_miniatura)
    if photo is not None:
        _mostrar_photo(photo)


def actualizar_photo():
    """Solicita el ID y los datos nuevos de una foto, y muestra el resultado."""
    id_photo = _solicitar_id_photo()
    id_album = solicitar_entero('Ingrese ID del álbum', 1, max_albums)
    titulo = solicitar_texto('Nuevo título de la foto')
    url = solicitar_url('Nueva URL de la foto')
    url_miniatura = solicitar_url('Nueva URL de la miniatura')

    photo = update_photo(id_photo, id_album, titulo, url, url_miniatura)
    if photo is not None:
        _mostrar_photo(photo)


def eliminar_photo():
    """Solicita el ID de una foto y la elimina."""
    id_photo = _solicitar_id_photo()
    delete_photo(id_photo)
