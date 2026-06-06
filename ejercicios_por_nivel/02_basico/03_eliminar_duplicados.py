""" NIVEL 02 - BÁSICO | Ejercicio 03: Eliminar Duplicados
========================================================
Escribe una función que reciba una lista y retorne una nueva lista
sin elementos duplicados, manteniendo el orden original.
"""

def eliminar_duplicados(lista: list) -> list:
    lista_sin_duplicados = []

    for i in lista:
        if i not in lista_sin_duplicados:
            lista_sin_duplicados.append(i)

    return lista_sin_duplicados

list = [1, 2, 4, 4, 1, 6]
print(eliminar_duplicados(list))
