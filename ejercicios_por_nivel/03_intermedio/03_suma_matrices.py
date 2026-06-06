"""
NIVEL 03 - INTERMEDIO | Ejercicio 03: Suma de Matrices
=========================================================
Escribe una función que reciba dos matrices (listas de listas) del mismo
tamaño y retorne su suma elemento a elemento.
"""

matriz_1 = [
    [14, 25, 36],
    [43, 15, 62],
    [72, 38, 49]
]

matriz_2 = [
    [12, 24, 3],
    [44, 25, 6],
    [76, 87, 91]
]

def suma_matrices(a: list[list[int]], b: list[list[int]]) -> list[list[int]]:
    resultado = []

    for i, filas in enumerate(a):
        resultado.append([])
        for j, columnas in enumerate(filas):
            suma = columnas + b[i][j]
            resultado[i].append(suma)


    return resultado


print(suma_matrices(matriz_1, matriz_2))
