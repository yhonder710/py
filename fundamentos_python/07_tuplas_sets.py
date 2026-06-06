"""
FUNDAMENTO 07: Tuplas y Sets
============================
Tuplas (inmutables), sets (sin duplicados), frozenset.
"""

# ============================
# T U P L A S
# ============================

# --- Creación ---
tupla_vacia = ()
tupla1 = (1, 2, 3)
tupla2 = 1, 2, 3           # sin parentesis
tupla_un_elemento = (5,)   # coma obligatoria
sin_tupla = (5)            # esto es int, no tupla

print(type(tupla_un_elemento))  # <class 'tuple'>
print(type(sin_tupla))          # <class 'int'>

# --- Indexación y slicing (igual que listas) ---
t = (10, 20, 30, 40, 50)
print(t[0])     # 10
print(t[-1])    # 50
print(t[1:3])   # (20, 30)
print(t.count(20))  # 1
print(t.index(30))  # 2

# --- Inmutabilidad ---
# t[0] = 99  # ERROR: las tuplas no se pueden modificar

# --- Desempaquetado ---
punto = (3, 7)
x, y = punto
print(f"x={x}, y={y}")  # x=3, y=7

# --- desempaquetado extendido (*) ---
primero, *resto, ultimo = (1, 2, 3, 4, 5)
print(primero)  # 1
print(resto)    # [2, 3, 4]
print(ultimo)   # 5

# --- Swap con tuplas ---
a, b = 1, 2
a, b = b, a   # ahora a=2, b=1

# --- Como clave de diccionario ---
coordenadas = {}
coordenadas[(0, 0)] = "origen"
coordenadas[(1, 2)] = "punto A"

# ============================
# S E T S
# ============================

# --- Creación ---
set_vacio = set()   # {} es dict vacio
numeros = {1, 2, 3, 2, 1}  # {1, 2, 3} (sin duplicados)
print(numeros)

# --- Desde iterable ---
print(set([1, 2, 2, 3, 3]))  # {1, 2, 3}
print(set("abacaba"))        # {'a', 'b', 'c'}

# --- Operaciones ---
a = {1, 2, 3, 4}
b = {3, 4, 5, 6}

print(a | b)   # union: {1,2,3,4,5,6}
print(a & b)   # interseccion: {3,4}
print(a - b)   # diferencia: {1,2}
print(a ^ b)   # diferencia simetrica: {1,2,5,6}

print(2 in a)  # True
print(a.isdisjoint({7, 8}))  # True (sin elementos comunes)
print(a.issubset({1, 2, 3, 4, 5}))  # True
print(a.issuperset({1, 2}))  # True

# --- Métodos ---
s = {1, 2, 3}
s.add(4)           # {1, 2, 3, 4}
s.update([5, 6])   # {1, 2, 3, 4, 5, 6}
s.discard(6)       # elimina si existe (no error)
s.discard(99)      # no hace nada
s.remove(5)        # elimina, pero ERROR si no existe
s.pop()            # elimina y retorna elemento arbitrario
# s.clear()        # vacia el set

# ============================
# F R O Z E N S E T
# ============================
fs = frozenset([1, 2, 3])
# fs.add(4)  # ERROR: inmutable
# pero se puede usar como clave de dict

if __name__ == "__main__":
    print(f"\nTupla: {t}")
    print(f"Set: {numeros}")
    print(f"Frozenset: {fs}")
