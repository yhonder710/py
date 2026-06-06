"""
FUNDAMENTO 10: Comprehensions y Generator Expressions
======================================================
Forma concisa de crear listas, sets, diccionarios.
"""

# --- List comprehension ---
# [expresion for elemento in iterable if condicion]

# Basica
cuadrados = [x**2 for x in range(10)]
print(cuadrados)  # [0, 1, 4, 9, ..., 81]

# Con filtro
pares = [x for x in range(20) if x % 2 == 0]
print(pares)  # [0, 2, 4, ..., 18]

# Con operacion y filtro
pares_cuadrado = [x**2 for x in range(10) if x % 2 == 0]
print(pares_cuadrado)  # [0, 4, 16, 36, 64]

# Doble bucle
pares_ordenados = [(x, y) for x in [1, 2] for y in [3, 4]]
print(pares_ordenados)  # [(1,3), (1,4), (2,3), (2,4)]

# Anidado con condicion
nums = [x for x in range(20) if x > 5 if x < 15]
print(nums)  # [6, 7, ..., 14]

# --- Set comprehension ---
cuadrados_set = {x**2 for x in range(10)}
print(cuadrados_set)  # {0, 1, 4, 9, ..., 81}

# --- Dict comprehension ---
cuadrados_dict = {x: x**2 for x in range(5)}
print(cuadrados_dict)  # {0:0, 1:1, 2:4, 3:9, 4:16}

# Invertir dict
original = {"a": 1, "b": 2, "c": 3}
invertido = {v: k for k, v in original.items()}
print(invertido)  # {1: 'a', 2: 'b', 3: 'c'}

# Filtrar dict
filtrado = {k: v for k, v in original.items() if v > 1}
print(filtrado)  # {'b': 2, 'c': 3}

# --- Generator expression ---
# Similar a list comp pero con () - NO crea la lista en memoria
generador = (x**2 for x in range(5))
print(generador)  # <generator object>
print(list(generador))  # [0, 1, 4, 9, 16]

# Consumir perezosamente
gen = (x for x in range(10) if x % 2 == 0)
for n in gen:
    print(n, end=" ")  # 0 2 4 6 8
print()

# --- Comparación memoria ---
import sys
lista = [x for x in range(1000)]
gen = (x for x in range(1000))
print(f"Lista: {sys.getsizeof(lista)} bytes")  # ~9000
print(f"Generator: {sys.getsizeof(gen)} bytes")  # ~200

# --- Aplanar lista anidada ---
anidada = [[1, 2], [3, 4], [5, 6]]
plana = [num for sublist in anidada for num in sublist]
print(plana)  # [1, 2, 3, 4, 5, 6]

# --- Aplicar funcion en comprehension ---
def cuadrado(x):
    return x * x

resultado = [cuadrado(x) for x in range(5)]
print(resultado)  # [0, 1, 4, 9, 16]

# --- Condicional ternario en comprehension ---
etiquetas = ["par" if x % 2 == 0 else "impar" for x in range(5)]
print(etiquetas)  # ['par', 'impar', 'par', 'impar', 'par']

# --- zip con comprehension ---
nombres = ["Ana", "Luis", "Eva"]
edades = [25, 30, 22]
personas = {nombre: edad for nombre, edad in zip(nombres, edades)}
print(personas)  # {'Ana': 25, 'Luis': 30, 'Eva': 22}

if __name__ == "__main__":
    print(f"\nSuma total: {sum(x**2 for x in range(10))}")
