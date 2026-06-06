"""
FUNDAMENTO 06: Listas
=====================
Mutables, ordenadas, métodos, slicing, list comprehension.
"""

# --- Creación ---
vacia = []
numeros = [1, 2, 3, 4, 5]
mixta = [1, "hola", 3.14, True, [1, 2]]
print(lista := [x for x in range(5)])  # [0, 1, 2, 3, 4]

# --- Indexación y slicing (igual que strings) ---
nums = [10, 20, 30, 40, 50]
print(nums[0])     # 10
print(nums[-1])    # 50
print(nums[1:3])   # [20, 30]
print(nums[::-1])  # [50, 40, 30, 20, 10]

# --- Métodos principales ---
lista = [3, 1, 4, 1, 5]
lista.append(9)      # [3, 1, 4, 1, 5, 9]
lista.insert(0, 99)  # [99, 3, 1, 4, 1, 5, 9]
lista.extend([6, 7]) # [99, 3, 1, 4, 1, 5, 9, 6, 7]
lista.remove(1)      # elimina 1ra aparicion de 1
valor = lista.pop()  # elimina y retorna ultimo
valor = lista.pop(0) # elimina y retorna indice 0
lista.sort()         # ordena ascendente
lista.sort(reverse=True) # descendente
lista.reverse()      # invierte orden
indice = lista.index(4)  # posicion del 4
conteo = lista.count(1)  # cuantas veces aparece 1
copia = lista.copy()     # copia superficial
lista.clear()            # vacia la lista

# --- Slicing para modificar ---
nums = [1, 2, 3, 4, 5]
nums[1:3] = [20, 30]   # [1, 20, 30, 4, 5]
nums[1:3] = []          # elimina [1, 4, 5]

# --- Listas multidimensionales ---
matriz = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9],
]
print(matriz[0][1])  # 2

# --- Recorrer matriz ---
for fila in matriz:
    for col in fila:
        print(col, end=" ")
    print()

# --- Pilas (LIFO) con listas ---
pila = []
pila.append(1)  # push
pila.append(2)
pila.append(3)
print(pila.pop())  # 3
print(pila.pop())  # 2

# --- Colas (FIFO) -> usar collections.deque ---
from collections import deque
cola = deque(["a", "b"])
cola.append("c")
print(cola.popleft())  # a
print(cola.popleft())  # b

if __name__ == "__main__":
    print(f"\nMatriz[0][1]: {matriz[0][1]}")
    print(f"Cola restante: {list(cola)}")
