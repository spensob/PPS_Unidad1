r"""
test_programas.py

Pruebas unitarias (unittest) de los programas binario.py y lista.py.
Se simula lo que escribe el usuario sin necesidad de teclado.

Las conversaciones están PARAMETRIZADAS: cada caso es la lista de entradas
del usuario y el valor que debe devolver el programa.

Autor: Sergio Peña Sobrado
"""

import io
import unittest
from contextlib import redirect_stdout
from unittest.mock import patch

import binario
import lista

# (entradas del usuario, valor devuelto esperado)
CONVERSACIONES_BINARIO = [
    (["1001"], 9),
    (["  1011  "], 11),                 # se ignoran los espacios exteriores
    (["Hola", "102", "", "110"], 6),    # entradas no válidas y luego una válida
]

CONVERSACIONES_LISTA = [
    (["14"], True),
    (["7"], False),
    ([" 19 "], True),
    (["cero", "0", "21", "1"], True),   # no entero, fuera de rango, válido
    (["2.5", "-3", "20"], False),
]


def conversar(programa, entradas):
    """Ejecuta el programa con las entradas dadas; devuelve (resultado, mensajes)."""
    respuestas = iter(entradas)
    mensajes = []
    resultado = programa.ejecutar(leer=lambda _: next(respuestas),
                                  escribir=mensajes.append)
    return resultado, mensajes


class TestProgramaBinario(unittest.TestCase):
    """Pruebas del programa binario.py."""

    def test_conversaciones(self):
        for entradas, esperado in CONVERSACIONES_BINARIO:
            with self.subTest(entradas=entradas):
                resultado, mensajes = conversar(binario, entradas)
                self.assertEqual(resultado, esperado)
                # Un mensaje de error por cada entrada no válida + el resultado.
                self.assertEqual(len(mensajes), len(entradas))

    def test_muestra_el_decimal_por_pantalla(self):
        with patch("builtins.input", side_effect=["1011"]):
            pantalla = io.StringIO()
            with redirect_stdout(pantalla):
                binario.ejecutar()
        self.assertIn("equivale a 11 en decimal", pantalla.getvalue())

    def test_fin_de_entrada_no_lanza_error(self):
        for excepcion in (EOFError, KeyboardInterrupt):
            with self.subTest(excepcion=excepcion.__name__):
                def leer(_):
                    raise excepcion
                self.assertIsNone(binario.ejecutar(leer=leer, escribir=lambda _: None))


class TestProgramaLista(unittest.TestCase):
    """Pruebas del programa lista.py."""

    def test_conversaciones(self):
        for entradas, esperado in CONVERSACIONES_LISTA:
            with self.subTest(entradas=entradas):
                resultado, mensajes = conversar(lista, entradas)
                self.assertEqual(resultado, esperado)
                self.assertEqual(len(mensajes), len(entradas))

    def test_muestra_el_resultado_por_pantalla(self):
        with patch("builtins.input", side_effect=["15"]):
            pantalla = io.StringIO()
            with redirect_stdout(pantalla):
                lista.ejecutar()
        self.assertIn("SÍ está en la lista", pantalla.getvalue())

    def test_fin_de_entrada_no_lanza_error(self):
        for excepcion in (EOFError, KeyboardInterrupt):
            with self.subTest(excepcion=excepcion.__name__):
                def leer(_):
                    raise excepcion
                self.assertIsNone(lista.ejecutar(leer=leer, escribir=lambda _: None))


if __name__ == "__main__":
    unittest.main(verbosity=2)
