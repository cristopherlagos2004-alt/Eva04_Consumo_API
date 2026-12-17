"""Operaciones de negocio para el recurso photos de JSONPlaceholder."""

import requests
from prettytable import PrettyTable

from auxiliares.respuestas import (
    mostrar_error,
    mostrar_exito,
    respuesta_exitosa,
    tiempo_espera
)
from auxiliares.urls import photos_url


def get_photos(tabla: PrettyTable):
    """Carga las fotos en la tabla recibida y la devuelve."""
    respuesta = requests.get(photos_url, timeout=tiempo_espera)

    if respuesta_exitosa(respuesta) and respuesta.content:
        tabla.field_names = ['Id', 'Id Álbum', 'Título', 'URL', 'URL Miniatura']
        tabla.max_width = {
            'Título': 30,
            'URL': 36,
            'URL Miniatura': 36
        }

        for photo in respuesta.json():
            tabla.add_row([
                photo['id'],
                photo['albumId'],
                photo['title'],
                photo['url'],
                photo['thumbnailUrl']
            ])
    elif respuesta_exitosa(respuesta):
        print('La API no devolvió fotos.')
    else:
        mostrar_error('No se pudieron obtener las fotos', respuesta)

    return tabla


def get_photo_by_id(photo_id):
    """Obtiene y devuelve una foto por su ID."""
    respuesta = requests.get(f'{photos_url}/{photo_id}', timeout=tiempo_espera)

    if respuesta_exitosa(respuesta) and respuesta.content:
        return respuesta.json()
    if respuesta_exitosa(respuesta):
        print(f'La API no devolvió la foto {photo_id}.')
    else:
        mostrar_error(f'No se pudo obtener la foto {photo_id}', respuesta)

    return None


def post_photos(album_id, title, url, thumbnail_url):
    """Crea una foto en el álbum indicado y la devuelve."""
    photo = {
        'albumId': album_id,
        'title': title,
        'url': url,
        'thumbnailUrl': thumbnail_url
    }
    respuesta = requests.post(photos_url, json=photo, timeout=tiempo_espera)

    if respuesta_exitosa(respuesta):
        mostrar_exito('Foto creada con éxito', respuesta)
        if respuesta.content:
            return respuesta.json()
    else:
        mostrar_error('No se pudo crear la foto', respuesta)

    return None


def update_photo(photo_id, album_id, title, url, thumbnail_url):
    """Actualiza los datos de una foto existente y la devuelve."""
    photo = {
        'albumId': album_id,
        'title': title,
        'url': url,
        'thumbnailUrl': thumbnail_url
    }
    respuesta = requests.put(
        f'{photos_url}/{photo_id}', json=photo, timeout=tiempo_espera
    )

    if respuesta_exitosa(respuesta):
        mostrar_exito(f'Foto {photo_id} actualizada con éxito', respuesta)
        if respuesta.content:
            return respuesta.json()
    else:
        mostrar_error(f'No se pudo actualizar la foto {photo_id}', respuesta)

    return None


def delete_photo(photo_id):
    """Elimina la foto indicada por su ID."""
    respuesta = requests.delete(f'{photos_url}/{photo_id}', timeout=tiempo_espera)

    if respuesta_exitosa(respuesta):
        mostrar_exito(f'Foto {photo_id} eliminada con éxito', respuesta)
    else:
        mostrar_error(f'No se pudo eliminar la foto {photo_id}', respuesta)
