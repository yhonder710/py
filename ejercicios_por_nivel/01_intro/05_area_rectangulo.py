"""
NIVEL 01 - INTRO | Ejercicio 05: Área del Rectángulo
=======================================================
Escribe una función que calcule el área de un rectángulo.
Si alguno de los lados es menor o igual a 0, retorna 0.
"""

def area_rectangulo(base: float, altura: float) -> float:

    resultado = base * altura

    return resultado

print(area_rectangulo(5.0, 4.0))
