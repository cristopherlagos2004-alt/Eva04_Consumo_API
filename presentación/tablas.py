"""Funciones que muestran los resultados en tablas, compartidas por los recursos."""

from prettytable import PrettyTable, HRuleStyle


def crear_tabla():
    """Crea una tabla vacía con una línea entre cada fila."""
    return PrettyTable(hrules=HRuleStyle.ALL)


def mostrar_listado(tabla):
    """Muestra la tabla de una consulta general y cuántos registros tiene."""
    if len(tabla.rows) > 0:
        print(tabla)
        print(f'Total de registros: {len(tabla.rows)}')


def mostrar_detalle(campos):
    """Muestra un solo registro, con un campo en cada fila."""
    tabla = crear_tabla()
    tabla.field_names = ['Campo', 'Valor']
    tabla.max_width = {'Valor': 70}
    tabla.align = 'l'

    for campo, valor in campos.items():
        tabla.add_row([campo, valor])
    print(tabla)
