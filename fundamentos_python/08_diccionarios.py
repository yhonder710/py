"""
FUNDAMENTO 08: Diccionarios
============================
Pares clave-valor, métodos, dict comprehensions, merge (|).
"""

# --- Creación ---
vacio = {}
persona = {"nombre": "Ana", "edad": 25, "ciudad": "Madrid"}
alternativo = dict(nombre="Ana", edad=25, ciudad="Madrid")
desde_pares = dict([("a", 1), ("b", 2)])

# --- Acceso ---
print(persona["nombre"])       # Ana
print(persona.get("edad"))     # 25 (no lanza error si falta)
print(persona.get("pais", "Desconocido"))  # valor por defecto

# persona["inexistente"]  # KeyError!

# --- Modificar ---
persona["edad"] = 26          # modificar existente
persona["email"] = "ana@mail.com"  # agregar nuevo

# --- Eliminar ---
del persona["email"]          # eliminar clave
valor = persona.pop("ciudad") # eliminar y retornar valor
# persona.popitem()           # elimina ultimo insertado

# --- Recorrer ---
for clave in persona:
    print(clave)
for valor in persona.values():
    print(valor)
for clave, valor in persona.items():
    print(f"{clave}: {valor}")

# --- Verificar existencia ---
print("nombre" in persona)   # True
print("apellido" in persona) # False

# --- Métodos útiles ---
claves = list(persona.keys())      # lista de claves
valores = list(persona.values())   # lista de valores
items = list(persona.items())      # lista de tuplas

copia = persona.copy()             # copia superficial
persona.update({"edad": 27, "pais": "España"})  # merge/actualizar

# --- Valores por defecto con setdefault ---
persona.setdefault("telefono", "000-000")  # solo asigna si no existe

# --- defaultdict (collections) ---
from collections import defaultdict

# Valor por defecto automatico
contador = defaultdict(int)
contador["a"] += 1  # no error, crea con 0
contador["b"] += 1
print(dict(contador))  # {'a': 1, 'b': 1}

agrupado = defaultdict(list)
agrupado["frutas"].append("manzana")
agrupado["frutas"].append("pera")
print(dict(agrupado))  # {'frutas': ['manzana', 'pera']}

# --- Merge con | (Python 3.9+) ---
d1 = {"a": 1, "b": 2}
d2 = {"b": 3, "c": 4}
merged = d1 | d2       # {'a': 1, 'b': 3, 'c': 4}
d1 |= d2               # d1.update(d2) in-place

# --- Contar frecuencias ---
texto = "python programming"
frecuencias = {}
for letra in texto:
    frecuencias[letra] = frecuencias.get(letra, 0) + 1
print(frecuencias)

# --- Diccionario como switch (reemplaza match en Py<3.10) ---
def operacion(op, a, b):
    return {
        "suma": a + b,
        "resta": a - b,
        "mult": a * b,
        "div": a / b if b != 0 else "error",
    }.get(op, "operacion desconocida")

print(operacion("suma", 5, 3))  # 8

if __name__ == "__main__":
    print(f"\nPersona: {persona}")
    print(f"Merge: {merged}")
