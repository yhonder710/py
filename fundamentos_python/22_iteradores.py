"""
FUNDAMENTO 22: Iteradores e Itertools
======================================
__iter__, __next__, iter(), StopIteration, itertools.
"""

import itertools

# --- Iterador básico ---
class Contador:
    def __init__(self, limite):
        self.limite = limite
        self.actual = 0
    
    def __iter__(self):
        return self
    
    def __next__(self):
        if self.actual >= self.limite:
            raise StopIteration
        valor = self.actual
        self.actual += 1
        return valor

for num in Contador(5):
    print(num, end=" ")  # 0 1 2 3 4
print()

# --- Iterador infinito ---
class Fibonacci:
    def __iter__(self):
        self.a, self.b = 0, 1
        return self
    
    def __next__(self):
        valor = self.a
        self.a, self.b = self.b, self.a + self.b
        return valor

fib = Fibonacci()
for _ in range(10):
    print(next(fib), end=" ")  # 0 1 1 2 3 5 8 13 21 34
print()

# --- iter() con callable y sentinel ---
import random

def aleatorio_parar():
    """Genera aleatorios hasta que salga 5."""
    return random.randint(1, 5)

for valor in iter(aleatorio_parar, 5):  # para cuando retorne 5
    print(valor, end=" ")
print("(encontrado 5, paró)")

# -------------------------------------------------------------------
# I T E R T O O L S
# -------------------------------------------------------------------

# --- count(start, step) - infinito ---
for i in itertools.count(10, 2):
    if i > 20:
        break
    print(i, end=" ")  # 10 12 14 16 18 20
print()

# --- cycle(iterable) - infinito ---
colores = itertools.cycle(["rojo", "verde", "azul"])
for _ in range(6):
    print(next(colores), end=" ")  # rojo verde azul rojo verde azul
print()

# --- repeat(element, times) ---
for i in itertools.repeat("OK", 3):
    print(i, end=" ")  # OK OK OK
print()

# --- chain(*iterables) - concatenar ---
resultado = list(itertools.chain([1, 2], [3, 4], [5]))
print(resultado)  # [1, 2, 3, 4, 5]

# --- chain.from_iterable - desde iterable de iterables ---
anidado = [[1, 2], [3, 4], [5]]
print(list(itertools.chain.from_iterable(anidado)))  # [1, 2, 3, 4, 5]

# --- zip_longest - como zip pero rellena el más corto ---
a = [1, 2, 3]
b = ["a", "b"]
print(list(itertools.zip_longest(a, b, fillvalue=None)))
# [(1, 'a'), (2, 'b'), (3, None)]

# --- product - producto cartesiano ---
print(list(itertools.product([1, 2], ["a", "b"])))
# [(1, 'a'), (1, 'b'), (2, 'a'), (2, 'b')]

# --- permutations - permutaciones ---
print(list(itertools.permutations("ABC", 2)))
# [('A', 'B'), ('A', 'C'), ('B', 'A'), ('B', 'C'), ('C', 'A'), ('C', 'B')]

# --- combinations - combinaciones (sin orden) ---
print(list(itertools.combinations("ABC", 2)))
# [('A', 'B'), ('A', 'C'), ('B', 'C')]

# --- combinations_with_replacement ---
print(list(itertools.combinations_with_replacement("ABC", 2)))
# [('A', 'A'), ('A', 'B'), ('A', 'C'), ('B', 'B'), ('B', 'C'), ('C', 'C')]

# --- accumulate - suma acumulativa (por defecto) ---
print(list(itertools.accumulate([1, 2, 3, 4])))  # [1, 3, 6, 10]

# Con función
import operator
print(list(itertools.accumulate([1, 2, 3, 4], operator.mul)))  # [1, 2, 6, 24]

# --- takewhile / dropwhile ---
nums = [1, 3, 5, 2, 4, 6]
print(list(itertools.takewhile(lambda x: x < 5, nums)))  # [1, 3]
print(list(itertools.dropwhile(lambda x: x < 5, nums)))  # [5, 2, 4, 6]

# --- filterfalse (opuesto de filter) ---
nums = [1, 2, 3, 4, 5, 6]
print(list(itertools.filterfalse(lambda x: x % 2 == 0, nums)))  # [1, 3, 5]

# --- groupby - agrupar elementos adyacentes ---
datos = [("a", 1), ("a", 2), ("b", 3), ("b", 4), ("a", 5)]
datos.sort()  # groupby requiere datos ordenados
for clave, grupo in itertools.groupby(datos, key=lambda x: x[0]):
    print(f"{clave}: {list(grupo)}")

# --- islice - slicing perezoso ---
print(list(itertools.islice(range(10), 5)))        # [0,1,2,3,4]
print(list(itertools.islice(range(10), 2, 8, 2)))  # [2,4,6]

# --- starmap - como map pero desempaqueta args ---
puntos = [(1, 2), (3, 4)]
print(list(itertools.starmap(lambda x, y: x + y, puntos)))  # [3, 7]

# --- tee - copiar iterador en n ---
original = iter([1, 2, 3])
copia1, copia2 = itertools.tee(original, 2)
print(list(copia1))  # [1, 2, 3]
print(list(copia2))  # [1, 2, 3]

# --- Ventanas deslizantes con itertools ---
def ventanas(iterable, n):
    iteradores = itertools.tee(iterable, n)
    for i, it in enumerate(iteradores):
        for _ in range(i):
            next(it, None)
    return zip(*iteradores)

print(list(ventanas([1, 2, 3, 4, 5], 3)))
# [(1, 2, 3), (2, 3, 4), (3, 4, 5)]

if __name__ == "__main__":
    print("\nIteradores completado")
