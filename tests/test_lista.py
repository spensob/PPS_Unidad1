r"""
test_lista.py

Pruebas unitarias (unittest) de estaEnRango y estaEnLista
(app/lista/funciones.py).

Los casos están PARAMETRIZADOS en listas: para añadir una prueba basta con
añadir una tupla (argumentos, resultado esperado).

Autor: Sergio Peña Sobrado
"""

import unittest

from app.lista.funciones import estaEnLista, estaEnRango
from tests.base import PruebaParametrizada

LISTA_EJERCICIO = [6, 14, 11, 3, 2, 1, 15, 19]

# --- estaEnRango: ((valor, minimo, maximo), esperado) -----------------------

DENTRO_DEL_RANGO = [
    ((5, 1, 20), True),
    ((1, 1, 20), True),             # extremo inferior incluido
    ((20, 1, 20), True),            # extremo superior incluido
    ((7, 7, 7), True),              # rango de un solo valor
    ((0, -5, 5), True),             # negativos
    ((2.5, 1, 3), True),            # decimales
    ((10**20, 0, 10**21), True),    # enteros muy grandes
]

FUERA_DEL_RANGO = [
    ((0, 1, 20), False),            # justo por debajo
    ((21, 1, 20), False),           # justo por encima
    ((0.999, 1, 20), False),
    ((20.001, 1, 20), False),
    ((-1, 1, 20), False),
    ((5, 20, 1), False),            # mínimo mayor que máximo: rango vacío
]

DATOS_NO_NUMERICOS = [
    (("5", 1, 20), False),          # el valor llega como texto
    ((5, "1", 20), False),
    ((5, 1, "20"), False),
    ((None, 1, 20), False),
    ((5, None, None), False),
    ((True, 0, 2), False),          # True no debe tratarse como 1
    ((float("nan"), 1, 20), False), # NaN no está en ningún rango
    (([5], 1, 20), False),
]

# --- estaEnLista: ((valor, lista), esperado) --------------------------------

EN_LA_LISTA = [((n, LISTA_EJERCICIO), True) for n in LISTA_EJERCICIO] + [
    ((6.0, LISTA_EJERCICIO), True),  # 6.0 == 6
    (("a", ["a", "b"]), True),       # funciona con cualquier tipo de dato
    ((None, [None]), True),
    ((3, (1, 2, 3)), True),          # tupla
    ((3, {1, 2, 3}), True),          # conjunto
]

FUERA_DE_LA_LISTA = [((n, LISTA_EJERCICIO), False)
                     for n in range(1, 21) if n not in LISTA_EJERCICIO] + [
    ((0, LISTA_EJERCICIO), False),
    ((-6, LISTA_EJERCICIO), False),
    (("6", LISTA_EJERCICIO), False),  # texto, no número
    ((6, []), False),                  # lista vacía
    ((True, [1]), False),              # True no es el número 1
    ((1, [True]), False),
    (([6], LISTA_EJERCICIO), False),
]

LISTAS_NO_VALIDAS = [
    ((6, None), False),
    ((6, 6), False),                   # un número en lugar de una lista
    (("a", "abc"), False),             # una cadena no es una lista
    ((6, {6: "seis"}), False),         # diccionario
]


class TestEstaEnRango(PruebaParametrizada):
    """Pruebas de la función estaEnRango."""

    def test_valores_dentro_del_rango(self):
        self.comprobar_casos(estaEnRango, DENTRO_DEL_RANGO)

    def test_valores_fuera_del_rango(self):
        self.comprobar_casos(estaEnRango, FUERA_DEL_RANGO)

    def test_datos_no_numericos_devuelven_false(self):
        self.comprobar_casos(estaEnRango, DATOS_NO_NUMERICOS)

    def test_rango_del_ejercicio_completo(self):
        # Todos los enteros de -5 a 25 frente al rango 1..20 del ejercicio.
        casos = [((n, 1, 20), 1 <= n <= 20) for n in range(-5, 26)]
        self.comprobar_casos(estaEnRango, casos)


class TestEstaEnLista(PruebaParametrizada):
    """Pruebas de la función estaEnLista."""

    def test_valores_en_la_lista(self):
        self.comprobar_casos(estaEnLista, EN_LA_LISTA)

    def test_valores_fuera_de_la_lista(self):
        self.comprobar_casos(estaEnLista, FUERA_DE_LA_LISTA)

    def test_listas_no_validas_devuelven_false(self):
        self.comprobar_casos(estaEnLista, LISTAS_NO_VALIDAS)

    def test_no_modifica_la_lista(self):
        lista = list(LISTA_EJERCICIO)
        estaEnLista(14, lista)
        estaEnLista(99, lista)
        self.assertEqual(lista, LISTA_EJERCICIO)


if __name__ == "__main__":
    unittest.main(verbosity=2)
