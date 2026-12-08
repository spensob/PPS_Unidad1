r"""
test_binario.py

Pruebas unitarias (unittest) de esBinario y binarioADecimal
(app/binario/funciones.py).

Los casos están PARAMETRIZADOS en listas: para añadir una prueba basta con
añadir una tupla (argumentos, resultado esperado).

Autor: Sergio Peña Sobrado
"""

import unittest

from app.binario.funciones import binarioADecimal, esBinario
from tests.base import PruebaParametrizada

# --- esBinario: (argumentos, esperado) --------------------------------------

BINARIOS_VALIDOS = [
    (("1001",), True),          # ejemplo del enunciado
    (("0",), True),
    (("1",), True),
    (("0000",), True),          # ceros a la izquierda
    (("1111111111111111",), True),
    (("1" * 1000,), True),      # cadena muy larga
]

CADENAS_NO_BINARIAS = [
    (("Hola",), False),         # ejemplo del enunciado
    (("102",), False),          # dígito no binario
    (("2",), False),
    (("1001a",), False),        # letra al final
    (("a1001",), False),        # letra al principio
    (("10 01",), False),        # espacio en medio
    ((" 1001",), False),        # espacio delante
    (("1001\n",), False),       # salto de línea
    (("-101",), False),         # signo negativo
    (("+101",), False),
    (("0b101",), False),        # prefijo de Python
    (("1.01",), False),         # decimal
    (("1_000",), False),        # separador de Python
    (("１０",), False),          # dígitos de ancho completo (Unicode)
    (("",), False),             # cadena vacía
    (("   ",), False),          # solo espacios
]

TIPOS_NO_VALIDOS = [
    ((None,), False),
    ((1001,), False),           # número, no cadena
    ((0,), False),
    ((True,), False),
    ((1.0,), False),
    ((["1", "0"],), False),     # lista de caracteres binarios
    ((b"1001",), False),        # bytes
    (({"1": 0},), False),
]

# --- binarioADecimal: (binario, decimal esperado) ---------------------------

CONVERSIONES = [
    ("0", 0),
    ("1", 1),
    ("10", 2),
    ("1001", 9),
    ("1011", 11),
    ("11111111", 255),
    ("00000101", 5),
    ("10000000000", 1024),
]


class TestEsBinario(PruebaParametrizada):
    """Pruebas de la función esBinario."""

    def test_binarios_validos(self):
        self.comprobar_casos(esBinario, BINARIOS_VALIDOS)

    def test_cadenas_no_binarias(self):
        self.comprobar_casos(esBinario, CADENAS_NO_BINARIAS)

    def test_tipos_no_validos_devuelven_false(self):
        self.comprobar_casos(esBinario, TIPOS_NO_VALIDOS)

    def test_sin_argumentos_lanza_typeerror(self):
        # Llamar sin el parámetro obligatorio es un error de programación.
        with self.assertRaises(TypeError):
            esBinario()


class TestBinarioADecimal(unittest.TestCase):
    """Pruebas de la conversión de binario a decimal."""

    def test_conversiones_conocidas(self):
        for binario, decimal in CONVERSIONES:
            with self.subTest(binario=binario):
                self.assertEqual(binarioADecimal(binario), decimal)

    def test_coincide_con_int_base_2(self):
        # Comprobación exhaustiva contra la conversión de Python.
        for numero in range(0, 1025):
            binario = format(numero, "b")
            with self.subTest(binario=binario):
                self.assertEqual(binarioADecimal(binario), int(binario, 2))

    def test_entrada_no_binaria_lanza_valueerror(self):
        for argumentos, _ in CADENAS_NO_BINARIAS + TIPOS_NO_VALIDOS:
            with self.subTest(entrada=argumentos[0]):
                with self.assertRaises(ValueError):
                    binarioADecimal(*argumentos)


if __name__ == "__main__":
    unittest.main(verbosity=2)
