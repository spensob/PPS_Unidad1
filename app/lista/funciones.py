r"""
funciones.py  (paquete app.lista)

Funciones reutilizables para comprobar si un valor está dentro de un rango y
si pertenece a una lista.

    estaEnRango(valor, minimo, maximo) -> True / False
    estaEnLista(valor, lista)          -> True / False

Tarea 3 de las Prácticas de Evaluación de la Unidad 1 (Puesta en Producción
Segura), basada en el ejercicio 3 del capítulo «Funciones» del libro de
Jon Vadillo.

Autor: Sergio Peña Sobrado
"""

import math
from numbers import Real


def _es_numero(valor):
    """
    True si el valor es un número real utilizable en una comparación.

    Se excluyen los booleanos (en Python True == 1) y los valores NaN, que no
    son ni mayores ni menores que ningún número.
    """
    if isinstance(valor, bool) or not isinstance(valor, Real):
        return False
    return not (isinstance(valor, float) and math.isnan(valor))


# Nota: los nombres no siguen PEP 8 (esta_en_rango...), pero las cabeceras
# las fija el enunciado y se respetan tal cual.
def estaEnRango(valor, minimo, maximo):
    """
    Devuelve True o False determinando que valor se encuentra entre el
    mínimo y el máximo (ambos incluidos).

    Ejemplos:
        estaEnRango(5, 1, 20)   -> True
        estaEnRango(20, 1, 20)  -> True   (los extremos cuentan)
        estaEnRango(21, 1, 20)  -> False

    Devuelve False, sin lanzar excepciones, si alguno de los tres datos no
    es un número (texto, None, booleanos, NaN) o si el mínimo es mayor que
    el máximo, porque entonces el rango está vacío.
    """
    if not (_es_numero(valor) and _es_numero(minimo) and _es_numero(maximo)):
        return False
    # Si minimo > maximo la comparación encadenada ya es False: rango vacío.
    return minimo <= valor <= maximo


def estaEnLista(valor, lista):
    """
    Devuelve True o False determinando si el valor está en la lista.

    Acepta listas, tuplas y conjuntos. Con cualquier otro tipo (None, un
    número, una cadena de texto...) devuelve False en lugar de lanzar una
    excepción.

    A diferencia del operador «in», no confunde los booleanos con los
    números: estaEnLista(True, [1]) es False y estaEnLista(1, [True]) también.
    """
    if not isinstance(lista, (list, tuple, set, frozenset)):
        return False
    for elemento in lista:
        mismo_tipo_logico = isinstance(elemento, bool) == isinstance(valor, bool)
        if mismo_tipo_logico and elemento == valor:
            return True
    return False
