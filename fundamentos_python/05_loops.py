"""
FUNDAMENTO 05: Bucles (Loops)
=============================
for, while, break, continue, else, enumerate, zip.
"""

# --- for con range ---
for i in range(5):     # 0 a 4
    print(i, end=" ")  # 0 1 2 3 4
print()

for i in range(2, 8, 2):  # inicio, fin, paso
    print(i, end=" ")      # 2 4 6
print()

# --- for sobre colecciones ---
frutas = ["manzana", "pera", "uva"]
for fruta in frutas:
    print(fruta)

# --- enumerate ---
for idx, fruta in enumerate(frutas, start=1):
    print(f"{idx}. {fruta}")

# --- zip ---
nombres = ["Ana", "Luis", "Eva"]
edades = [25, 30, 22]
for nombre, edad in zip(nombres, edades):
    print(f"{nombre}: {edad}")

# --- for con diccionarios ---
d = {"a": 1, "b": 2, "c": 3}
for clave in d:
    print(clave)
for valor in d.values():
    print(valor)
for clave, valor in d.items():
    print(f"{clave} -> {valor}")

# --- while ---
contador = 0
while contador < 5:
    print(contador, end=" ")
    contador += 1
print()

# --- break ---
for i in range(10):
    if i == 5:
        break
    print(i, end=" ")  # 0 1 2 3 4
print()

# --- continue ---
for i in range(5):
    if i == 2:
        continue
    print(i, end=" ")  # 0 1 3 4
print()

# --- else en bucles ---
# El else se ejecuta si NO hubo break
for i in range(3):
    print(i)
else:
    print("No hubo break")

for i in range(3):
    if i == 1:
        break
    print(i)
else:
    print("No se ejecuta")  # no se ejecuta

# --- while + input (bucle hasta condicion) ---
while (entrada := input("Escribe 'salir': ")) != "salir":
    print(f"Escribiste: {entrada}")

if __name__ == "__main__":
    print("\nBucles completados")
