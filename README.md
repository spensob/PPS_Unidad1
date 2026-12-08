# PPS_Unidad1 — Prácticas de Evaluación de la Unidad 1

*Puesta en Producción Segura* · Autor: **Sergio Peña Sobrado**

Repositorio con las tareas 2 a 5 de las Prácticas de Evaluación de la Unidad 1.

| Tarea | Qué se pide | Dónde está |
|---|---|---|
| 2 | Programa que convierte un número binario a decimal, con la función `esBinario(strbinario)` | `binario.py`, `app/binario/funciones.py` |
| 3 | Ejercicio 3 del capítulo «Funciones» del libro de Jon Vadillo, con `estaEnRango(valor, minimo, maximo)` y `estaEnLista(valor, lista)` | `lista.py`, `app/lista/funciones.py` |
| 4 | Suite de tests con **unittest** de las 3 funciones | `tests/` |
| 5 | La misma batería de pruebas con **pytest** | `tests_pytest/`, `pytest.ini` |

## Estructura

```
PPS_Unidad1/
├── app/
│   ├── __init__.py
│   ├── binario/
│   │   ├── __init__.py
│   │   └── funciones.py        # esBinario(), binarioADecimal()
│   └── lista/
│       ├── __init__.py
│       └── funciones.py        # estaEnRango(), estaEnLista()
├── tests/                      # tarea 4: unittest
│   ├── __init__.py
│   ├── base.py                 # clase base con casos parametrizados
│   ├── suite.py                # TestSuite con todas las pruebas
│   ├── test_binario.py
│   ├── test_lista.py
│   └── test_programas.py
├── tests_pytest/               # tarea 5: pytest
│   ├── __init__.py
│   ├── test_funciones_pytest.py
│   └── test_programas_pytest.py
├── binario.py                  # programa de la tarea 2
├── lista.py                    # programa de la tarea 3
├── .venv/                      # entorno virtual (no se sube a Git)
├── .gitignore
├── pytest.ini
├── requirements.txt
├── README.md
└── LICENSE
```

## Instalación

```bash
git clone <URL de este repositorio>
cd PPS_Unidad1
python -m venv .venv
# Windows (cmd)
.venv\Scripts\activate.bat
# Linux / macOS
source .venv/bin/activate
pip install -r requirements.txt
```

## Uso

```
> python binario.py
Introduce un número binario: Hola
«Hola» no es un número binario. Usa solo los dígitos 0 y 1.
Introduce un número binario: 1001
El número binario 1001 equivale a 9 en decimal.

> python lista.py
Introduce un número del 1 al 20: 25
El número debe estar entre 1 y 20.
Introduce un número del 1 al 20: 14
El número 14 SÍ está en la lista [6, 14, 11, 3, 2, 1, 15, 19].
```

## Pruebas

```bash
python -m tests.suite      # tarea 4: suite de unittest (21 métodos de prueba)
python -m unittest -v      # lo mismo, con el descubrimiento automático
pytest                     # tarea 5: pytest (290 pruebas parametrizadas)
```

Las dos baterías prueban los mismos comportamientos no deseados: cadenas vacías,
espacios, signos, prefijos `0b`, dígitos Unicode, tipos que no son texto ni
número (`None`, listas, `bytes`), booleanos confundidos con números, `NaN`,
extremos del rango, rango invertido, colecciones que no son listas y la
entrada interrumpida con Ctrl+C / Ctrl+Z.

## Licencia

MIT — ver [LICENSE](LICENSE).
