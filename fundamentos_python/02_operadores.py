"""
FUNDAMENTO 02: Operadores
=========================
Aritméticos, comparación, lógicos, asignación, identidad, pertenencia.
"""

# --- Aritméticos ---
a, b = 10, 3
print(f"Suma: {a + b}")           # 13
print(f"Resta: {a - b}")          # 7
print(f"Multiplicación: {a * b}") # 30
print(f"División: {a / b}")       # 3.333...
print(f"División entera: {a // b}") # 3
print(f"Módulo: {a % b}")         # 1
print(f"Potencia: {a ** b}")      # 1000

# --- Comparación ---
print(f"Igual: {a == b}")         # False
print(f"Distinto: {a != b}")      # True
print(f"Mayor: {a > b}")          # True
print(f"Menor: {a < b}")          # False
print(f"Mayor o igual: {a >= b}") # True
print(f"Menor o igual: {a <= b}") # False

# --- Comparación encadenada ---
edad = 25
print(18 <= edad <= 65)  # True

# --- Lógicos ---
llueve = True
frio = False
print(f"AND: {llueve and frio}")   # False
print(f"OR: {llueve or frio}")     # True
print(f"NOT: {not llueve}")        # False

# --- Asignación compuesta ---
x = 5
x += 3   # x = x + 3 -> 8
x -= 2   # 6
x *= 4   # 24
x /= 3   # 8.0
x //= 2  # 4.0
x %= 3   # 1.0
x **= 2  # 1.0

# --- Identidad (is / is not) ---
lista1 = [1, 2]
lista2 = [1, 2]
lista3 = lista1
print(lista1 is lista3)   # True (mismo objeto)
print(lista1 is lista2)   # False (distinto objeto)
print(lista1 == lista2)   # True (mismo valor)

# --- Pertenencia (in / not in) ---
print("a" in "python")    # False
print(3 in [1, 2, 3])     # True
print("x" not in "hola")  # True

# --- Operador morsa (:=) - Python 3.8+ ---
if (n := len("hola")) > 3:
    print(f"La cadena tiene {n} caracteres")  # 4

if __name__ == "__main__":
    print("\nOperador morsa:", n)
