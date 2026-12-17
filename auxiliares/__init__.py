"""Utilidades y constantes auxiliares compartidas por la aplicación."""

from auxiliares.urls import (
    posts_url,
    comments_url,
    albums_url,
    photos_url,
    todos_url,
    users_url
)

from auxiliares.menus import (
    grupos
)

from auxiliares.limites import (
    max_posts,
    max_comments,
    max_albums,
    max_photos,
    max_todos,
    max_users
)

from auxiliares.respuestas import (
    tiempo_espera,
    respuesta_exitosa,
    mostrar_exito,
    mostrar_error
)
