"""
NIVEL 01 - INTRO | Ejercicio 04: Primer y Último Carácter
============================================================
Escribe una función que reciba un string y retorne una tupla
con su primer y último carácter. Si está vacío, retorna (None, None).
"""

def primero_ultimo(texto: str) -> tuple:
    primera_letra = ""
    segunda_letra = ""

    list = []

    for i in texto:
        list.append(i)

    total_indice = len(list) - 1

    primera_letra = list[0]
    segunda_letra = list[total_indice]
    

    resultado = (primera_letra, segunda_letra)

    print(resultado)
    return resultado

primero_ultimo("Valorant")
