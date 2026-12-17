"""Operaciones de negocio para el recurso comments de JSONPlaceholder."""

import requests
from prettytable import PrettyTable

from auxiliares.respuestas import (
    mostrar_error,
    mostrar_exito,
    respuesta_exitosa,
    tiempo_espera
)
from auxiliares.urls import comments_url


def get_comments(tabla: PrettyTable):
    """Carga los comentarios en la tabla recibida y la devuelve."""
    respuesta = requests.get(comments_url, timeout=tiempo_espera)

    if respuesta_exitosa(respuesta) and respuesta.content:
        tabla.field_names = ['Id', 'Id Publicación', 'Nombre', 'Correo', 'Contenido']
        tabla.max_width = {
            'Nombre': 22,
            'Correo': 33,
            'Contenido': 40
        }

        for comment in respuesta.json():
            tabla.add_row([
                comment['id'],
                comment['postId'],
                comment['name'],
                comment['email'],
                comment['body']
            ])
    elif respuesta_exitosa(respuesta):
        print('La API no devolvió comentarios.')
    else:
        mostrar_error('No se pudieron obtener los comentarios', respuesta)

    return tabla


def get_comment_by_id(comment_id):
    """Obtiene y devuelve un comentario por su ID."""
    respuesta = requests.get(f'{comments_url}/{comment_id}', timeout=tiempo_espera)

    if respuesta_exitosa(respuesta) and respuesta.content:
        return respuesta.json()
    if respuesta_exitosa(respuesta):
        print(f'La API no devolvió el comentario {comment_id}.')
    else:
        mostrar_error(f'No se pudo obtener el comentario {comment_id}', respuesta)

    return None


def post_comments(post_id, name, email, body):
    """Crea un comentario en la publicación indicada y lo devuelve."""
    comment = {
        'postId': post_id,
        'name': name,
        'email': email,
        'body': body
    }
    respuesta = requests.post(comments_url, json=comment, timeout=tiempo_espera)

    if respuesta_exitosa(respuesta):
        mostrar_exito('Comentario creado con éxito', respuesta)
        if respuesta.content:
            return respuesta.json()
    else:
        mostrar_error('No se pudo crear el comentario', respuesta)

    return None


def update_comment(comment_id, post_id, name, email, body):
    """Actualiza los datos de un comentario existente y lo devuelve."""
    comment = {
        'postId': post_id,
        'name': name,
        'email': email,
        'body': body
    }
    respuesta = requests.put(
        f'{comments_url}/{comment_id}', json=comment, timeout=tiempo_espera
    )

    if respuesta_exitosa(respuesta):
        mostrar_exito(f'Comentario {comment_id} actualizado con éxito', respuesta)
        if respuesta.content:
            return respuesta.json()
    else:
        mostrar_error(f'No se pudo actualizar el comentario {comment_id}', respuesta)

    return None


def delete_comment(comment_id):
    """Elimina el comentario indicado por su ID."""
    respuesta = requests.delete(f'{comments_url}/{comment_id}', timeout=tiempo_espera)

    if respuesta_exitosa(respuesta):
        mostrar_exito(f'Comentario {comment_id} eliminado con éxito', respuesta)
    else:
        mostrar_error(f'No se pudo eliminar el comentario {comment_id}', respuesta)
