"""Interfaz de usuario para las operaciones disponibles sobre users."""

from auxiliares import max_users
from negocio import (
    get_users,
    get_user_by_id,
    post_users,
    update_user,
    delete_user
)
from presentación.entradas import (
    solicitar_correo,
    solicitar_decimal,
    solicitar_entero,
    solicitar_texto
)
from presentación.tablas import crear_tabla, mostrar_detalle, mostrar_listado


def _solicitar_id_user():
    """Solicita un ID de usuario dentro del rango disponible."""
    return solicitar_entero('Ingrese ID del usuario', 1, max_users)


def _solicitar_address():
    """Solicita la dirección y la devuelve como el objeto anidado address."""
    return {
        'street': solicitar_texto('Calle'),
        'suite': solicitar_texto('Departamento o número'),
        'city': solicitar_texto('Ciudad'),
        'zipcode': solicitar_texto('Código postal'),
        # La API entrega las coordenadas como texto, por eso se convierten con str().
        'geo': {
            'lat': str(solicitar_decimal('Latitud', -90, 90)),
            'lng': str(solicitar_decimal('Longitud', -180, 180))
        }
    }


def _solicitar_company():
    """Solicita la empresa y la devuelve como el objeto anidado company."""
    return {
        'name': solicitar_texto('Nombre de la empresa'),
        'catchPhrase': solicitar_texto('Lema de la empresa'),
        'bs': solicitar_texto('Rubro de la empresa')
    }


def _mostrar_user(user):
    """Muestra los campos de un usuario, incluidos los de address y company."""
    address = user['address']
    company = user['company']
    mostrar_detalle({
        'Id': user['id'],
        'Nombre': user['name'],
        'Usuario': user['username'],
        'Correo': user['email'],
        'Calle': f"{address['street']}, {address['suite']}",
        'Ciudad': address['city'],
        'Código postal': address['zipcode'],
        'Latitud': address['geo']['lat'],
        'Longitud': address['geo']['lng'],
        'Teléfono': user['phone'],
        'Sitio web': user['website'],
        'Empresa': company['name'],
        'Lema': company['catchPhrase'],
        'Rubro': company['bs']
    })


def obtener_users():
    """Consulta los usuarios en negocio y los muestra en una tabla."""
    tabla_users = get_users(crear_tabla())
    mostrar_listado(tabla_users)


def obtener_user_por_id():
    """Solicita un ID y muestra el usuario correspondiente."""
    id_user = _solicitar_id_user()
    user = get_user_by_id(id_user)
    if user is not None:
        _mostrar_user(user)


def crear_user():
    """Solicita los datos requeridos, crea un usuario y muestra el resultado."""
    nombre = solicitar_texto('Nombre completo')
    usuario = solicitar_texto('Nombre de usuario')
    correo = solicitar_correo('Correo')
    direccion = _solicitar_address()
    telefono = solicitar_texto('Teléfono')
    sitio_web = solicitar_texto('Sitio web')
    empresa = _solicitar_company()

    user = post_users(nombre, usuario, correo, direccion, telefono, sitio_web, empresa)
    if user is not None:
        _mostrar_user(user)


def actualizar_user():
    """Solicita el ID y los datos nuevos de un usuario, y muestra el resultado."""
    id_user = _solicitar_id_user()
    nombre = solicitar_texto('Nuevo nombre completo')
    usuario = solicitar_texto('Nuevo nombre de usuario')
    correo = solicitar_correo('Nuevo correo')
    direccion = _solicitar_address()
    telefono = solicitar_texto('Nuevo teléfono')
    sitio_web = solicitar_texto('Nuevo sitio web')
    empresa = _solicitar_company()

    user = update_user(
        id_user, nombre, usuario, correo, direccion, telefono, sitio_web, empresa
    )
    if user is not None:
        _mostrar_user(user)


def eliminar_user():
    """Solicita el ID de un usuario y lo elimina."""
    id_user = _solicitar_id_user()
    delete_user(id_user)
