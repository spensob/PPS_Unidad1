r"""
suite.py

Suite de pruebas de la tarea 4. Reúne en un único unittest.TestSuite todas
las clases de prueba de las tres funciones (esBinario, estaEnRango,
estaEnLista) y de los dos programas.

Ejecución (desde la raíz del proyecto):
    python -m tests.suite

También se pueden lanzar con el descubrimiento automático de unittest:
    python -m unittest -v

Autor: Sergio Peña Sobrado
"""

import os
import platform
import sys
import unittest

from tests import test_binario, test_lista, test_programas

MODULOS_DE_PRUEBA = [test_binario, test_lista, test_programas]


def suite():
    """Devuelve un TestSuite con todas las pruebas del proyecto."""
    cargador = unittest.TestLoader()
    conjunto = unittest.TestSuite()
    for modulo in MODULOS_DE_PRUEBA:
        conjunto.addTests(cargador.loadTestsFromModule(modulo))
    return conjunto


def main():
    raiz = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    print(f"Proyecto : {raiz}")
    print(f"Equipo   : {platform.node()}  |  Python {platform.python_version()}")
    print("-" * 70)
    resultado = unittest.TextTestRunner(verbosity=2).run(suite())
    return 0 if resultado.wasSuccessful() else 1


if __name__ == "__main__":
    sys.exit(main())
