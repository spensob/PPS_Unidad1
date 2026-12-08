r"""
lista.py

Programa que pide al usuario un número del 1 al 20 y comprueba si está
dentro de la lista [6, 14, 11, 3, 2, 1, 15, 19]. Si el número no es válido
o está fuera del rango, avisa y lo vuelve a pedir.

Basado en el ejercicio 3 del capítulo «Funciones» del libro de Jon Vadillo.

Ejecución (desde la raíz del proyecto):
    python lista.py

Tarea 3 de las Prácticas de Evaluación de la Unidad 1 (Puesta en Producción
Segura).

Autor: Sergio Peña Sobrado
Dependencias: ninguna (solo el paquete app del propio proyecto)
"""

from app.lista.funciones import estaEnLista, estaEnRango

LISTA = [6, 14, 11, 3, 2, 1, 15, 19]
MINIMO = 1
MAXIMO = 20

MENSAJE_PETICION = f"Introduce un número del {MINIMO} al {MAXIMO}: "
MENSAJE_NO_ENTERO = "«{}» no es un número entero."
MENSAJE_FUERA_RANGO = f"El número debe estar entre {MINIMO} y {MAXIMO}."
MENSAJE_ESTA = "El número {} SÍ está en la lista " + str(LISTA) + "."
MENSAJE_NO_ESTA = "El número {} NO está en la lista " + str(LISTA) + "."
MENSAJE_FIN = "Programa finalizado."


def convertir_a_entero(texto):
    """Devuelve el texto convertido a int, o None si no es un entero."""
    try:
        return int(texto.strip())
    except ValueError:
        return None


def ejecutar(leer=None, escribir=None):
    """
    Pide un número hasta que sea un entero entre MINIMO y MAXIMO y muestra
    si está o no en LISTA.

    Las funciones de lectura y escritura se reciben como parámetros (por
    defecto input y print) para poder probar el programa sin teclado.
    Devuelve True o False según el número esté en la lista, o None si se
    cancela la entrada.
    """
    leer = leer or input
    escribir = escribir or print

    while True:
        try:
            texto = leer(MENSAJE_PETICION)
        except (EOFError, KeyboardInterrupt):
            escribir("\n" + MENSAJE_FIN)
            return None

        numero = convertir_a_entero(texto)
        if numero is None:
            escribir(MENSAJE_NO_ENTERO.format(texto.strip()))
            continue
        if not estaEnRango(numero, MINIMO, MAXIMO):
            escribir(MENSAJE_FUERA_RANGO)
            continue

        encontrado = estaEnLista(numero, LISTA)
        escribir((MENSAJE_ESTA if encontrado else MENSAJE_NO_ESTA).format(numero))
        return encontrado


def esperar_antes_de_salir():
    """
    Espera a que el usuario pulse Enter antes de terminar. Así la ventana no
    se cierra sola si el programa se abre con doble clic en Windows.
    """
    try:
        input("\nPulsa Enter para salir...")
    except (EOFError, KeyboardInterrupt):
        pass


if __name__ == "__main__":
    ejecutar()
    esperar_antes_de_salir()
