r"""
base.py

Clase base de las pruebas con unittest. Aporta un método que ejecuta una
lista de casos parametrizados (argumentos, resultado esperado):

    - cada caso se ejecuta en su propio subTest, así un fallo no detiene al
      resto e indica exactamente qué entrada ha fallado;
    - la llamada a la función se hace dentro de try/except: una excepción
      inesperada se registra como fallo con un mensaje claro;
    - el resultado se compara con assertEqual y además se exige que sea un
      bool (las tres funciones solo deben devolver True o False).

Autor: Sergio Peña Sobrado
"""

import unittest


class PruebaParametrizada(unittest.TestCase):
    """TestCase con utilidades para pruebas guiadas por listas de casos."""

    def comprobar_casos(self, funcion, casos):
        """
        funcion: función a probar.
        casos:   lista de tuplas (argumentos, esperado), donde argumentos es
                 una tupla con los parámetros de la llamada.
        """
        for argumentos, esperado in casos:
            llamada = f"{funcion.__name__}{argumentos!r}"
            with self.subTest(llamada=llamada):
                try:
                    resultado = funcion(*argumentos)
                except Exception as error:
                    self.fail(f"{llamada} lanzó {type(error).__name__}: {error}")
                self.assertEqual(resultado, esperado, msg=llamada)
                self.assertIsInstance(resultado, bool, msg=f"{llamada} no devuelve bool")
