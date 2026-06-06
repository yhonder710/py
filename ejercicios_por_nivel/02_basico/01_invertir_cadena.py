"""
NIVEL 02 - BÁSICO | Ejercicio 01: Invertir Cadena
====================================================
Escribe una función que reciba un string y lo retorne invertido
sin usar slicing [::-1] (usando un bucle).
"""

def invertir(texto: str) -> str:
    list = []
    resultado = ""

    for i in texto:
        minuscula = i.lower()
        list.insert(0, minuscula)

    resultado = "".join(list)
    return resultado

print(invertir("Valorant"))
