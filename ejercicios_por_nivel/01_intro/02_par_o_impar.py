"""
NIVEL 01 - INTRO | Ejercicio 02: Par o Impar
===============================================
Escribe una función que determine si un número es par o impar.
Retorna "par" o "impar".
"""

def par_o_impar(n: int) -> str:
    resultado = ""
    if n % 2 == 0: 
        print("par")
        resultado = "par"
    else:
        print("impar")
        resultado = "impar"

    return resultado


par_o_impar(8)
