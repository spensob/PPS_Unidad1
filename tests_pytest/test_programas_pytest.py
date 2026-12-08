r"""
test_programas_pytest.py

Pruebas de los programas binario.py y lista.py con pytest (tarea 5).
Usa los fixtures integrados de pytest:

    - monkeypatch: sustituye input() por una lista de respuestas;
    - capsys:      captura lo que el programa imprime por pantalla.

Autor: Sergio Peña Sobrado
"""

import pytest

import binario
import lista


def simular_teclado(monkeypatch, entradas):
    """Hace que input() devuelva, una tras otra, las entradas indicadas."""
    respuestas = iter(entradas)
    monkeypatch.setattr("builtins.input", lambda _mensaje="": next(respuestas))


@pytest.mark.parametrize("entradas, decimal", [
    (["1001"], 9),
    (["  1011  "], 11),
    (["Hola", "102", "", "110"], 6),
])
def test_programa_binario(monkeypatch, capsys, entradas, decimal):
    simular_teclado(monkeypatch, entradas)
    assert binario.ejecutar() == decimal
    salida = capsys.readouterr().out
    assert f"equivale a {decimal} en decimal" in salida
    # Un aviso por cada entrada no válida.
    assert salida.count("no es un número binario") == len(entradas) - 1


@pytest.mark.parametrize("entradas, esperado", [
    (["14"], True),
    (["7"], False),
    (["cero", "0", "21", "1"], True),
    (["2.5", "-3", "20"], False),
])
def test_programa_lista(monkeypatch, capsys, entradas, esperado):
    simular_teclado(monkeypatch, entradas)
    assert lista.ejecutar() is esperado
    salida = capsys.readouterr().out
    assert ("SÍ está" if esperado else "NO está") in salida


@pytest.mark.parametrize("programa", [binario, lista], ids=["binario", "lista"])
@pytest.mark.parametrize("excepcion", [EOFError, KeyboardInterrupt])
def test_fin_de_entrada_no_lanza_error(monkeypatch, capsys, programa, excepcion):
    def leer(_mensaje=""):
        raise excepcion
    monkeypatch.setattr("builtins.input", leer)
    assert programa.ejecutar() is None
    assert "Programa finalizado." in capsys.readouterr().out
