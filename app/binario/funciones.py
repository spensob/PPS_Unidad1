r"""
funciones.py  (paquete app.binario)

Funciones para trabajar con números binarios escritos como cadenas de texto.

    esBinario(strbinario)          -> True / False
    binarioADecimal(strbinario)    -> int

Tarea 2 de las Prácticas de Evaluación de la Unidad 1 (Puesta en Producción
Segura).

Autor: Sergio Peña Sobrado
"""

# Únicos caracteres válidos en un número binario.
DIGITOS_BINARIOS = frozenset("01")


# Nota: el nombre esBinario no sigue PEP 8 (es_binario), pero la cabecera la
# fija el enunciado y se respeta tal cual.
def esBinario(strbinario):
    """
    Devuelve True o False si la cadena de caracteres (strbinario) que se ha
    pasado como parámetro contiene una cadena binaria.

    Se considera binaria una cadena NO vacía formada únicamente por los
    caracteres '0' y '1'. No se admiten espacios, signos, prefijos como '0b'
    ni separadores.

    Ejemplos:
        esBinario("1001")  -> True
        esBinario("Hola")  -> False

    Si lo recibido no es una cadena (None, un número, una lista...) la
    función devuelve False en lugar de lanzar una excepción: la cabecera
    del enunciado indica que solo devuelve True o False.
    """
    if not isinstance(strbinario, str):
        return False
    if strbinario == "":
        return False
    # all() se detiene en el primer carácter que no sea 0 ni 1.
    return all(caracter in DIGITOS_BINARIOS for caracter in strbinario)


def binarioADecimal(strbinario):
    """
    Convierte una cadena binaria en su valor decimal (int).

    Se recorre la cadena de izquierda a derecha: en cada paso el valor
    acumulado se multiplica por 2 (desplazamiento de una posición) y se suma
    el bit actual. Es el mismo resultado que int(strbinario, 2).

    Ejemplo: "1011" -> ((1*2 + 0)*2 + 1)*2 + 1 = 11

    Lanza ValueError si la cadena no es binaria, para que nunca se convierta
    un dato incorrecto sin avisar.
    """
    if not esBinario(strbinario):
        raise ValueError(f"{strbinario!r} no es un número binario válido")

    decimal = 0
    for bit in strbinario:
        decimal = decimal * 2 + (1 if bit == "1" else 0)
    return decimal
