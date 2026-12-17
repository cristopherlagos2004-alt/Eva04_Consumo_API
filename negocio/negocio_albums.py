"""Operaciones de negocio para el recurso albums de JSONPlaceholder."""

import requests
from prettytable import PrettyTable

from auxiliares.respuestas import (
    mostrar_error,
    mostrar_exito,
    respuesta_exitosa,
    tiempo_espera
)
from auxiliares.urls import albums_url


def get_albums(tabla: PrettyTable):
    """Carga los álbumes en la tabla recibida y la devuelve."""
    respuesta = requests.get(albums_url, timeout=tiempo_espera)

    if respuesta_exitosa(respuesta) and respuesta.content:
        tabla.field_names = ['Id', 'Id Usuario', 'Título']
        tabla.max_width = {'Título': 75}

        for album in respuesta.json():
            tabla.add_row([album['id'], album['userId'], album['title']])
    elif respuesta_exitosa(respuesta):
        print('La API no devolvió álbumes.')
    else:
        mostrar_error('No se pudieron obtener los álbumes', respuesta)

    return tabla


def get_album_by_id(album_id):
    """Obtiene y devuelve un álbum por su ID."""
    respuesta = requests.get(f'{albums_url}/{album_id}', timeout=tiempo_espera)

    if respuesta_exitosa(respuesta) and respuesta.content:
        return respuesta.json()
    if respuesta_exitosa(respuesta):
        print(f'La API no devolvió el álbum {album_id}.')
    else:
        mostrar_error(f'No se pudo obtener el álbum {album_id}', respuesta)

    return None


def post_albums(user_id, title):
    """Crea un álbum asociado al usuario indicado y lo devuelve."""
    album = {
        'userId': user_id,
        'title': title
    }
    respuesta = requests.post(albums_url, json=album, timeout=tiempo_espera)

    if respuesta_exitosa(respuesta):
        mostrar_exito('Álbum creado con éxito', respuesta)
        if respuesta.content:
            return respuesta.json()
    else:
        mostrar_error('No se pudo crear el álbum', respuesta)

    return None


def update_album(album_id, user_id, title):
    """Actualiza los datos de un álbum existente y lo devuelve."""
    album = {
        'userId': user_id,
        'title': title
    }
    respuesta = requests.put(
        f'{albums_url}/{album_id}', json=album, timeout=tiempo_espera
    )

    if respuesta_exitosa(respuesta):
        mostrar_exito(f'Álbum {album_id} actualizado con éxito', respuesta)
        if respuesta.content:
            return respuesta.json()
    else:
        mostrar_error(f'No se pudo actualizar el álbum {album_id}', respuesta)

    return None


def delete_album(album_id):
    """Elimina el álbum indicado por su ID."""
    respuesta = requests.delete(f'{albums_url}/{album_id}', timeout=tiempo_espera)

    if respuesta_exitosa(respuesta):
        mostrar_exito(f'Álbum {album_id} eliminado con éxito', respuesta)
    else:
        mostrar_error(f'No se pudo eliminar el álbum {album_id}', respuesta)
