"""Operaciones de negocio para el recurso users de JSONPlaceholder.

En este recurso, address y company son objetos anidados: diccionarios que van
dentro del usuario. Además, address contiene otro objeto llamado geo.
"""

import requests
from prettytable import PrettyTable

from auxiliares.respuestas import (
    mostrar_error,
    mostrar_exito,
    respuesta_exitosa,
    tiempo_espera
)
from auxiliares.urls import users_url


def get_users(tabla: PrettyTable):
    """Carga los usuarios en la tabla recibida y la devuelve."""
    respuesta = requests.get(users_url, timeout=tiempo_espera)

    if respuesta_exitosa(respuesta) and respuesta.content:
        tabla.field_names = [
            'Id', 'Nombre', 'Usuario', 'Correo',
            'Dirección', 'Teléfono', 'Sitio web', 'Empresa'
        ]
        tabla.max_width = {
            'Nombre': 12,
            'Correo': 25,
            'Dirección': 20,
            'Teléfono': 14,
            'Empresa': 14
        }

        for user in respuesta.json():
            address = user['address']
            company = user['company']
            tabla.add_row([
                user['id'],
                user['name'],
                user['username'],
                user['email'],
                f"{address['street']}, {address['suite']}, {address['city']}",
                user['phone'],
                user['website'],
                company['name']
            ])
    elif respuesta_exitosa(respuesta):
        print('La API no devolvió usuarios.')
    else:
        mostrar_error('No se pudieron obtener los usuarios', respuesta)

    return tabla


def get_user_by_id(user_id):
    """Obtiene y devuelve un usuario por su ID."""
    respuesta = requests.get(f'{users_url}/{user_id}', timeout=tiempo_espera)

    if respuesta_exitosa(respuesta) and respuesta.content:
        return respuesta.json()
    if respuesta_exitosa(respuesta):
        print(f'La API no devolvió el usuario {user_id}.')
    else:
        mostrar_error(f'No se pudo obtener el usuario {user_id}', respuesta)

    return None


def post_users(name, username, email, address, phone, website, company):
    """Crea un usuario y lo devuelve. address y company son diccionarios."""
    user = {
        'name': name,
        'username': username,
        'email': email,
        'address': address,
        'phone': phone,
        'website': website,
        'company': company
    }
    respuesta = requests.post(users_url, json=user, timeout=tiempo_espera)

    if respuesta_exitosa(respuesta):
        mostrar_exito('Usuario creado con éxito', respuesta)
        if respuesta.content:
            return respuesta.json()
    else:
        mostrar_error('No se pudo crear el usuario', respuesta)

    return None


def update_user(user_id, name, username, email, address, phone, website, company):
    """Actualiza los datos de un usuario existente y lo devuelve."""
    user = {
        'name': name,
        'username': username,
        'email': email,
        'address': address,
        'phone': phone,
        'website': website,
        'company': company
    }
    respuesta = requests.put(f'{users_url}/{user_id}', json=user, timeout=tiempo_espera)

    if respuesta_exitosa(respuesta):
        mostrar_exito(f'Usuario {user_id} actualizado con éxito', respuesta)
        if respuesta.content:
            return respuesta.json()
    else:
        mostrar_error(f'No se pudo actualizar el usuario {user_id}', respuesta)

    return None


def delete_user(user_id):
    """Elimina el usuario indicado por su ID."""
    respuesta = requests.delete(f'{users_url}/{user_id}', timeout=tiempo_espera)

    if respuesta_exitosa(respuesta):
        mostrar_exito(f'Usuario {user_id} eliminado con éxito', respuesta)
    else:
        mostrar_error(f'No se pudo eliminar el usuario {user_id}', respuesta)
