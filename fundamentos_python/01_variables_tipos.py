"""
FUNDAMENTO 01: Variables y Tipos de Datos
==========================================
Python es dinámicamente tipado: las variables pueden cambiar de tipo.
"""

# --- Asignación básica ---
nombre = "Ana"        # str
edad = 25             # int
altura = 1.68         # float
es_estudiante = True  # bool

print(f"{nombre}, {edad} años, {altura}m, estudiante={es_estudiante}")

# --- Tipado dinámico ---
x = 10      # x es int
print(type(x))   # <class 'int'>
x = "hola"  # ahora x es str
print(type(x))   # <class 'str'>

# --- None ---
resultado = None  # ausencia de valor

# --- Múltiples asignaciones ---
a = b = c = 0
x, y, z = 1, 2, 3

# --- Conversión entre tipos ---
numero = int("42")       # str -> int
texto = str(3.14)        # float -> str
flotante = float("2.5")  # str -> float
booleano = bool(1)       # int -> bool (True para != 0)

# --- Verificación de tipo ---
print(isinstance(edad, int))  # True

# --- Números especiales ---
complejo = 3 + 4j
print(f"Parte real: {complejo.real}, imaginaria: {complejo.imag}")

# --- Variables privadas por convención ---
_interna = "no acceder directamente"

# --- Constantes por convención ---
PI = 3.1416
URL_BASE = "https://api.ejemplo.com"

if __name__ == "__main__":
    print("\n--- Ejemplos de tipos ---")
    print(f"int: {edad}, float: {altura}, bool: {es_estudiante}, str: {nombre}")
    print(f"None: {resultado}")
    print(f"Complejo: {complejo}")
