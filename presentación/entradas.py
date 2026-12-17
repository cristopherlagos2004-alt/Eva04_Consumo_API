"""Funciones que solicitan datos al usuario y los validan antes de enviarlos.

Cada función repite la pregunta mientras el dato no sea válido. Así, una entrada
incorrecta no interrumpe la aplicación.
"""

import re


def solicitar_texto(mensaje):
    """Solicita un texto que no puede quedar vacío."""
    while True:
        texto = input(f'{mensaje}: ').strip()
        if texto:
            return texto
        print('Este dato es obligatorio.')


def solicitar_entero(mensaje, minimo, maximo):
    """Solicita un número entero dentro del rango indicado."""
    while True:
        try:
            numero = int(solicitar_texto(f'{mensaje} [{minimo}-{maximo}]'))
        except ValueError:
            print('Ingrese un número entero válido.')
            continue
        if minimo <= numero <= maximo:
            return numero
        print(f'El número debe estar entre {minimo} y {maximo}.')


def solicitar_decimal(mensaje, minimo, maximo):
    """Solicita un número dentro del rango indicado. Acepta punto o coma decimal."""
    while True:
        texto = solicitar_texto(f'{mensaje} [{minimo} a {maximo}]')
        try:
            numero = float(texto.replace(',', '.'))
        except ValueError:
            print('Ingrese un número válido, por ejemplo 12.5.')
            continue
        if minimo <= numero <= maximo:
            return numero
        print(f'El número debe estar entre {minimo} y {maximo}.')


def solicitar_booleano(mensaje):
    """Solicita una respuesta sí o no y la devuelve como True o False."""
    while True:
        respuesta = solicitar_texto(f'{mensaje} [s/n]').lower()
        if respuesta in ('s', 'si', 'sí'):
            return True
        if respuesta in ('n', 'no'):
            return False
        print('Responda con s o n.')


def solicitar_correo(mensaje):
    """Solicita un correo con la forma nombre@dominio.extensión."""
    while True:
        correo = solicitar_texto(mensaje)
        if re.fullmatch(r'[^@\s]+@[^@\s]+\.[^@\s]+', correo):
            return correo
        print('Ingrese un correo válido, por ejemplo nombre@ejemplo.com.')


def solicitar_url(mensaje):
    """Solicita una dirección web que empiece con http:// o https://."""
    while True:
        url = solicitar_texto(mensaje)
        if re.fullmatch(r'https?://[^\s/]+\S*', url):
            return url
        print('Ingrese una URL completa, por ejemplo https://ejemplo.com/foto.png.')
