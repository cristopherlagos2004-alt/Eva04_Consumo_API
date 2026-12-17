"""Ayudas para revisar las respuestas HTTP, compartidas por los módulos de negocio."""

tiempo_espera = 10  # Segundos que se espera la respuesta de la API antes de dar error.


def respuesta_exitosa(respuesta):
    """Indica si el código HTTP corresponde a una respuesta exitosa (rango 2xx)."""
    return 200 <= respuesta.status_code < 300


def mostrar_exito(mensaje, respuesta):
    """Informa que la API aceptó un cambio y recuerda que es una simulación."""
    print(f'{mensaje} (código HTTP {respuesta.status_code}).')
    print('JSONPlaceholder simula el cambio: no queda guardado.')


def mostrar_error(mensaje, respuesta):
    """Informa qué no se pudo hacer y explica el código HTTP de error recibido."""
    codigo = respuesta.status_code

    if codigo == 404:
        motivo = 'no se encontró lo solicitado'
    elif 400 <= codigo < 500:
        motivo = 'la API rechazó la solicitud'
    elif codigo >= 500:
        motivo = 'la API tiene un problema en este momento'
    else:
        motivo = 'la API entregó una respuesta inesperada'

    print(f'{mensaje}: {motivo} (código HTTP {codigo}).')
