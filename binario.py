r"""
binario.py

Programa que pide al usuario un número binario y muestra por pantalla su
valor en formato decimal. Si lo escrito no es binario, avisa y lo vuelve a
pedir.

Ejecución (desde la raíz del proyecto):
    python binario.py

Tarea 2 de las Prácticas de Evaluación de la Unidad 1 (Puesta en Producción
Segura).

Autor: Sergio Peña Sobrado
Dependencias: ninguna (solo el paquete app del propio proyecto)
"""

from app.binario.funciones import binarioADecimal, esBinario

MENSAJE_PETICION = "Introduce un número binario: "
MENSAJE_ERROR = "«{}» no es un número binario. Usa solo los dígitos 0 y 1."
MENSAJE_RESULTADO = "El número binario {} equivale a {} en decimal."
MENSAJE_FIN = "Programa finalizado."


def ejecutar(leer=None, escribir=None):
    """
    Pide un número binario hasta que el usuario escriba uno válido y muestra
    su equivalente decimal.

    Las funciones de lectura y escritura se reciben como parámetros (por
    defecto input y print) para poder probar el programa sin teclado.
    Devuelve el valor decimal calculado, o None si se cancela la entrada.
    """
    leer = leer or input
    escribir = escribir or print

    while True:
        try:
            texto = leer(MENSAJE_PETICION)
        except (EOFError, KeyboardInterrupt):
            # Ctrl+Z / Ctrl+D o Ctrl+C: se termina sin traza de error.
            escribir("\n" + MENSAJE_FIN)
            return None

        # Se ignoran los espacios que el usuario deje al principio o al final.
        texto = texto.strip()
        if esBinario(texto):
            decimal = binarioADecimal(texto)
            escribir(MENSAJE_RESULTADO.format(texto, decimal))
            return decimal

        escribir(MENSAJE_ERROR.format(texto))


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
