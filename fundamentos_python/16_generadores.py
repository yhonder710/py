"""
FUNDAMENTO 16: Generadores
==========================
yield, generator expressions, yield from, send(), throw(), close().
"""

import sys

# --- Generador básico con yield ---
def contar_hasta(n):
    """Generador que cuenta de 1 a n."""
    i = 1
    while i <= n:
        yield i
        i += 1

for num in contar_hasta(5):
    print(num, end=" ")  # 1 2 3 4 5
print()

# --- Diferencia con lista ---
def cuadrados_lista(n):
    return [x**2 for x in range(n)]

def cuadrados_gen(n):
    for x in range(n):
        yield x**2

# El generador no almacena todo en memoria
gen = cuadrados_gen(10)
print(list(gen))  # [0, 1, 4, 9, ..., 81]

# --- Generador infinito ---
def numeros_pares():
    n = 0
    while True:
        yield n
        n += 2

pares = numeros_pares()
for _ in range(5):
    print(next(pares), end=" ")  # 0 2 4 6 8
print()

# --- Consumir manualmente con next() ---
gen = contar_hasta(3)
print(next(gen))  # 1
print(next(gen))  # 2
print(next(gen))  # 3
# print(next(gen))  # StopIteration

# --- Generator expression ---
# Similar a list comprehension pero con ()
gen_expr = (x**2 for x in range(5))
print(gen_expr)       # <generator object>
print(sum(gen_expr))  # 30 (0+1+4+9+16)

# --- yield from (delegar a otro generador) ---
def sub_generador():
    yield "A"
    yield "B"
    yield "C"

def generador_principal():
    yield "Inicio"
    yield from sub_generador()
    yield "Fin"

print(list(generador_principal()))  # ['Inicio', 'A', 'B', 'C', 'Fin']

# --- send() - enviar valores al generador ---
def receptor():
    while True:
        valor = yield
        print(f"Recibido: {valor}")

r = receptor()
next(r)          # inicializar (avanza hasta el yield)
r.send("hola")   # Recibido: hola
r.send(42)       # Recibido: 42

# --- Generador bidireccional con send() ---
def acumulador():
    total = 0
    while True:
        valor = yield total
        if valor is not None:
            total += valor

acc = acumulador()
next(acc)                  # inicializar
print(acc.send(10))        # 10
print(acc.send(5))         # 15
print(acc.send(20))        # 35

# --- throw() - lanzar excepción al generador ---
def generador_seguro():
    try:
        yield 1
        yield 2
        yield 3
    except ValueError:
        print("Error capturado en el generador")
        yield "error handled"

g = generador_seguro()
print(next(g))  # 1
print(g.throw(ValueError))  # Error capturado... -> "error handled"

# --- close() - cerrar generador ---
def generador_interminable():
    try:
        i = 0
        while True:
            yield i
            i += 1
    except GeneratorExit:
        print("Generador cerrado")

g = generador_interminable()
print(next(g))  # 0
print(next(g))  # 1
g.close()

# --- Pipeline con generadores ---
def leer_datos(n):
    for i in range(n):
        yield i

def procesar_pares(gen):
    for dato in gen:
        if dato % 2 == 0:
            yield dato * 10

def mostrar(gen):
    for dato in gen:
        print(f"Resultado: {dato}")

pipeline = mostrar(procesar_pares(leer_datos(6)))
# pipeline consumirá todo bajo demanda
# (sin crear listas intermedias)
list(pipeline)  # Resultado: 0, Resultado: 20, Resultado: 40

# --- Ventaja de memoria ---
lista = [x for x in range(1000)]
gen = (x for x in range(1000))
print(f"Lista: {sys.getsizeof(lista)} bytes")
print(f"Gen: {sys.getsizeof(gen)} bytes")

if __name__ == "__main__":
    print(f"\nSuma con gen: {sum(x**2 for x in range(10))}")
