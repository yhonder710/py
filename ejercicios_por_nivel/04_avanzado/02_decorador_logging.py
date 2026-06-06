"""
NIVEL 04 - AVANZADO | Ejercicio 02: Decorador con Logging
=============================================================
Escribe un decorador llamado `con_log` que registre en consola el nombre
de la función, sus argumentos y el resultado cada vez que se llama.
"""

def con_log(func):
    pass


@con_log
def sumar(a: int, b: int) -> int:
    return a + b
