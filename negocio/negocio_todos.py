"""Operaciones de negocio para el recurso todos (tareas) de JSONPlaceholder."""

import requests
from prettytable import PrettyTable

from auxiliares.respuestas import (
    mostrar_error,
    mostrar_exito,
    respuesta_exitosa,
    tiempo_espera
)
from auxiliares.urls import todos_url


def get_todos(tabla: PrettyTable):
    """Carga las tareas en la tabla recibida y la devuelve."""
    respuesta = requests.get(todos_url, timeout=tiempo_espera)

    if respuesta_exitosa(respuesta) and respuesta.content:
        tabla.field_names = ['Id', 'Id Usuario', 'Título', 'Completada']
        tabla.max_width = {'Título': 75}

        for todo in respuesta.json():
            # completed llega como True o False y se muestra como Sí o No.
            completada = 'Sí' if todo['completed'] else 'No'
            tabla.add_row([todo['id'], todo['userId'], todo['title'], completada])
    elif respuesta_exitosa(respuesta):
        print('La API no devolvió tareas.')
    else:
        mostrar_error('No se pudieron obtener las tareas', respuesta)

    return tabla


def get_todo_by_id(todo_id):
    """Obtiene y devuelve una tarea por su ID."""
    respuesta = requests.get(f'{todos_url}/{todo_id}', timeout=tiempo_espera)

    if respuesta_exitosa(respuesta) and respuesta.content:
        return respuesta.json()
    if respuesta_exitosa(respuesta):
        print(f'La API no devolvió la tarea {todo_id}.')
    else:
        mostrar_error(f'No se pudo obtener la tarea {todo_id}', respuesta)

    return None


def post_todos(user_id, title, completed):
    """Crea una tarea asociada al usuario indicado y la devuelve."""
    todo = {
        'userId': user_id,
        'title': title,
        'completed': completed
    }
    respuesta = requests.post(todos_url, json=todo, timeout=tiempo_espera)

    if respuesta_exitosa(respuesta):
        mostrar_exito('Tarea creada con éxito', respuesta)
        if respuesta.content:
            return respuesta.json()
    else:
        mostrar_error('No se pudo crear la tarea', respuesta)

    return None


def update_todo(todo_id, user_id, title, completed):
    """Actualiza los datos de una tarea existente y la devuelve."""
    todo = {
        'userId': user_id,
        'title': title,
        'completed': completed
    }
    respuesta = requests.put(f'{todos_url}/{todo_id}', json=todo, timeout=tiempo_espera)

    if respuesta_exitosa(respuesta):
        mostrar_exito(f'Tarea {todo_id} actualizada con éxito', respuesta)
        if respuesta.content:
            return respuesta.json()
    else:
        mostrar_error(f'No se pudo actualizar la tarea {todo_id}', respuesta)

    return None


def delete_todo(todo_id):
    """Elimina la tarea indicada por su ID."""
    respuesta = requests.delete(f'{todos_url}/{todo_id}', timeout=tiempo_espera)

    if respuesta_exitosa(respuesta):
        mostrar_exito(f'Tarea {todo_id} eliminada con éxito', respuesta)
    else:
        mostrar_error(f'No se pudo eliminar la tarea {todo_id}', respuesta)
