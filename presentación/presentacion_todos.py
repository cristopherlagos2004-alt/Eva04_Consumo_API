"""Interfaz de usuario para las operaciones disponibles sobre todos (tareas)."""

from auxiliares import max_todos, max_users
from negocio import (
    get_todos,
    get_todo_by_id,
    post_todos,
    update_todo,
    delete_todo
)
from presentación.entradas import solicitar_booleano, solicitar_entero, solicitar_texto
from presentación.tablas import crear_tabla, mostrar_detalle, mostrar_listado


def _solicitar_id_todo():
    """Solicita un ID de tarea dentro del rango disponible."""
    return solicitar_entero('Ingrese ID de la tarea', 1, max_todos)


def _mostrar_todo(todo):
    """Muestra los campos de una tarea. completed es booleano: se muestra Sí o No."""
    mostrar_detalle({
        'Id': todo['id'],
        'Id Usuario': todo['userId'],
        'Título': todo['title'],
        'Completada': 'Sí' if todo['completed'] else 'No'
    })


def obtener_todos():
    """Consulta las tareas en negocio y las muestra en una tabla."""
    tabla_todos = get_todos(crear_tabla())
    mostrar_listado(tabla_todos)


def obtener_todo_por_id():
    """Solicita un ID y muestra la tarea correspondiente."""
    id_todo = _solicitar_id_todo()
    todo = get_todo_by_id(id_todo)
    if todo is not None:
        _mostrar_todo(todo)


def crear_todo():
    """Solicita los datos requeridos, crea una tarea y muestra el resultado."""
    id_usuario = solicitar_entero('Ingrese ID de usuario', 1, max_users)
    titulo = solicitar_texto('Título de la tarea')
    completada = solicitar_booleano('¿Está completada?')

    todo = post_todos(id_usuario, titulo, completada)
    if todo is not None:
        _mostrar_todo(todo)


def actualizar_todo():
    """Solicita el ID y los datos nuevos de una tarea, y muestra el resultado."""
    id_todo = _solicitar_id_todo()
    id_usuario = solicitar_entero('Ingrese ID de usuario', 1, max_users)
    titulo = solicitar_texto('Nuevo título de la tarea')
    completada = solicitar_booleano('¿Está completada?')

    todo = update_todo(id_todo, id_usuario, titulo, completada)
    if todo is not None:
        _mostrar_todo(todo)


def eliminar_todo():
    """Solicita el ID de una tarea y la elimina."""
    id_todo = _solicitar_id_todo()
    delete_todo(id_todo)
