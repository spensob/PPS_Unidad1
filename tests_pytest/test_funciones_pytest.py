r"""
test_funciones_pytest.py

Pruebas de esBinario, estaEnRango y estaEnLista con el framework de
terceros pytest (tarea 5). Cubren los mismos casos que la suite de unittest
de la tarea 4, escritos al estilo de pytest:

    - @pytest.mark.parametrize genera una prueba independiente por caso;
    - se usa assert normal (pytest muestra los valores al fallar);
    - pytest.raises comprueba las excepciones esperadas;
    - pytest.fail convierte una excepción inesperada en un fallo claro.

Ejecución (desde la raíz del proyecto):
    pytest -v

Autor: Sergio Peña Sobrado
"""

import pytest

from app.binario.funciones import binarioADecimal, esBinario
from app.lista.funciones import estaEnLista, estaEnRango

LISTA_EJERCICIO = [6, 14, 11, 3, 2, 1, 15, 19]


def llamar(funcion, *argumentos):
    """Llama a la función y convierte cualquier excepción inesperada en un fallo."""
    try:
        return funcion(*argumentos)
    except Exception as error:
        pytest.fail(f"{funcion.__name__}{argumentos!r} lanzó "
                    f"{type(error).__name__}: {error}")


# ---------------------------------------------------------------------------
# esBinario
# ---------------------------------------------------------------------------

@pytest.mark.parametrize("cadena", [
    "1001", "0", "1", "0000", "1111111111111111", "1" * 1000,
])
def test_esbinario_cadenas_binarias(cadena):
    assert llamar(esBinario, cadena) is True


@pytest.mark.parametrize("cadena", [
    "Hola", "102", "2", "1001a", "a1001", "10 01", " 1001", "1001\n",
    "-101", "+101", "0b101", "1.01", "1_000", "１０", "", "   ",
])
def test_esbinario_cadenas_no_binarias(cadena):
    assert llamar(esBinario, cadena) is False


@pytest.mark.parametrize("dato", [
    None, 1001, 0, True, 1.0, ["1", "0"], b"1001", {"1": 0},
], ids=lambda d: type(d).__name__)
def test_esbinario_tipos_no_validos(dato):
    assert llamar(esBinario, dato) is False


@pytest.mark.parametrize("binario, decimal", [
    ("0", 0), ("1", 1), ("10", 2), ("1001", 9), ("1011", 11),
    ("11111111", 255), ("00000101", 5), ("10000000000", 1024),
])
def test_binario_a_decimal(binario, decimal):
    assert binarioADecimal(binario) == decimal


@pytest.mark.parametrize("numero", range(0, 1025, 7))
def test_binario_a_decimal_coincide_con_int(numero):
    binario = format(numero, "b")
    assert binarioADecimal(binario) == int(binario, 2)


@pytest.mark.parametrize("dato", ["Hola", "", "0b1", None, 101])
def test_binario_a_decimal_rechaza_no_binarios(dato):
    with pytest.raises(ValueError):
        binarioADecimal(dato)


# ---------------------------------------------------------------------------
# estaEnRango
# ---------------------------------------------------------------------------

@pytest.mark.parametrize("valor, minimo, maximo, esperado", [
    (5, 1, 20, True), (1, 1, 20, True), (20, 1, 20, True), (7, 7, 7, True),
    (0, -5, 5, True), (2.5, 1, 3, True), (10**20, 0, 10**21, True),
    (0, 1, 20, False), (21, 1, 20, False), (0.999, 1, 20, False),
    (20.001, 1, 20, False), (-1, 1, 20, False), (5, 20, 1, False),
])
def test_estaenrango_numeros(valor, minimo, maximo, esperado):
    assert llamar(estaEnRango, valor, minimo, maximo) is esperado


@pytest.mark.parametrize("valor, minimo, maximo", [
    ("5", 1, 20), (5, "1", 20), (5, 1, "20"), (None, 1, 20), (5, None, None),
    (True, 0, 2), (float("nan"), 1, 20), ([5], 1, 20),
])
def test_estaenrango_datos_no_numericos(valor, minimo, maximo):
    assert llamar(estaEnRango, valor, minimo, maximo) is False


@pytest.mark.parametrize("numero", range(-5, 26))
def test_estaenrango_rango_del_ejercicio(numero):
    assert estaEnRango(numero, 1, 20) is (1 <= numero <= 20)


# ---------------------------------------------------------------------------
# estaEnLista
# ---------------------------------------------------------------------------

@pytest.mark.parametrize("numero", range(1, 21))
def test_estaenlista_numeros_del_ejercicio(numero):
    assert llamar(estaEnLista, numero, LISTA_EJERCICIO) is (numero in LISTA_EJERCICIO)


@pytest.mark.parametrize("valor, coleccion, esperado", [
    (6.0, LISTA_EJERCICIO, True), ("a", ["a", "b"], True), (None, [None], True),
    (3, (1, 2, 3), True), (3, {1, 2, 3}, True),
    (0, LISTA_EJERCICIO, False), (-6, LISTA_EJERCICIO, False),
    ("6", LISTA_EJERCICIO, False), (6, [], False), (True, [1], False),
    (1, [True], False), ([6], LISTA_EJERCICIO, False),
])
def test_estaenlista_casos_especiales(valor, coleccion, esperado):
    assert llamar(estaEnLista, valor, coleccion) is esperado


@pytest.mark.parametrize("coleccion", [None, 6, "abc", {6: "seis"}],
                         ids=["None", "int", "str", "dict"])
def test_estaenlista_colecciones_no_validas(coleccion):
    assert llamar(estaEnLista, 6, coleccion) is False


def test_estaenlista_no_modifica_la_lista():
    lista = list(LISTA_EJERCICIO)
    estaEnLista(14, lista)
    assert lista == LISTA_EJERCICIO
