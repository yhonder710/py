"""
NIVEL 02 - BÁSICO | Ejercicio 02: Números Primos
===================================================
Escribe una función que determine si un número es primo.
Un número primo solo es divisible por 1 y por sí mismo.
"""

def es_primo(n: int) -> bool:
    # Los números menores o iguales a 1 no son primos
    if n <= 1:
        return False
        
    # El 2 es el único primo par
    if n == 2:
        return True
        
    # Excluimos los demás números pares
    if n % 2 == 0:
        return False
        
    # Evaluamos solo los números impares hasta la raíz cuadrada de n
    # (Si tiene un divisor mayor que su raíz, obligatoriamente tendrá otro menor)
    for i in range(3, int(n**0.5) + 1, 2):
        if n % i == 0:
            return False  # Si es divisible por otro número, no es primo
            
    return True  # Si pasó todas las pruebas, es primo


for i in range(100):
    print(i, es_primo(i))
