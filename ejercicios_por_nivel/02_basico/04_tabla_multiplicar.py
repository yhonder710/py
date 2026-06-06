"""
NIVEL 02 - BÁSICO | Ejercicio 04: Tabla de Multiplicar
=========================================================
Escribe una función que reciba un número n y retorne una lista
con su tabla de multiplicar del 1 al 10.
"""

def tabla_multiplicar(n: int) -> list[int]:
    tabla = []

    for i in range(10):
        tabla.append((i + 1) * n)

    return tabla

print(tabla_multiplicar(5))
    
