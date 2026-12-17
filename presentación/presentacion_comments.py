"""Interfaz de usuario para las operaciones disponibles sobre comments."""

from auxiliares import max_comments, max_posts
from negocio import (
    get_comments,
    get_comment_by_id,
    post_comments,
    update_comment,
    delete_comment
)
from presentación.entradas import solicitar_correo, solicitar_entero, solicitar_texto
from presentación.tablas import crear_tabla, mostrar_detalle, mostrar_listado


def _solicitar_id_comment():
    """Solicita un ID de comentario dentro del rango disponible."""
    return solicitar_entero('Ingrese ID del comentario', 1, max_comments)


def _mostrar_comment(comment):
    """Muestra los campos de un comentario."""
    mostrar_detalle({
        'Id': comment['id'],
        'Id Publicación': comment['postId'],
        'Nombre': comment['name'],
        'Correo': comment['email'],
        'Contenido': comment['body']
    })


def obtener_comments():
    """Consulta los comentarios en negocio y los muestra en una tabla."""
    tabla_comments = get_comments(crear_tabla())
    mostrar_listado(tabla_comments)


def obtener_comment_por_id():
    """Solicita un ID y muestra el comentario correspondiente."""
    id_comment = _solicitar_id_comment()
    comment = get_comment_by_id(id_comment)
    if comment is not None:
        _mostrar_comment(comment)


def crear_comment():
    """Solicita los datos requeridos, crea un comentario y muestra el resultado."""
    id_post = solicitar_entero('Ingrese ID de la publicación', 1, max_posts)
    nombre = solicitar_texto('Nombre del comentario')
    correo = solicitar_correo('Correo del autor')
    contenido = solicitar_texto('Contenido del comentario')

    comment = post_comments(id_post, nombre, correo, contenido)
    if comment is not None:
        _mostrar_comment(comment)


def actualizar_comment():
    """Solicita el ID y los datos nuevos de un comentario, y muestra el resultado."""
    id_comment = _solicitar_id_comment()
    id_post = solicitar_entero('Ingrese ID de la publicación', 1, max_posts)
    nombre = solicitar_texto('Nuevo nombre del comentario')
    correo = solicitar_correo('Nuevo correo del autor')
    contenido = solicitar_texto('Nuevo contenido del comentario')

    comment = update_comment(id_comment, id_post, nombre, correo, contenido)
    if comment is not None:
        _mostrar_comment(comment)


def eliminar_comment():
    """Solicita el ID de un comentario y lo elimina."""
    id_comment = _solicitar_id_comment()
    delete_comment(id_comment)
