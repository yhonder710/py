"""
NIVEL 01 - INTRO | Ejercicio 03: Contar Hasta N
==================================================
Escribe una función que reciba un número n y retorne una lista
con todos los números del 1 al n.
"""

def contar(n: int) -> list[int]:
    list_num = []

    for i in range(n):
        list_num.append(i + 1)
    
    print(list_num)
    return list_num

contar(10)
