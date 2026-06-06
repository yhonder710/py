"""
NIVEL 02 - BÁSICO | Ejercicio 05: Dígitos de un Número
==========================================================
Escribe una función que reciba un número entero positivo y retorne
la suma de sus dígitos.
"""

def suma_digitos(n: int) -> int:
    suma = 0

    
    while n > 0:
    
        ultimo_digito = n % 10
        suma += ultimo_digito

        n = n // 10

    return suma

print(suma_digitos(4502))
