"""
FUNDAMENTO 13: Archivos (File I/O)
==================================
Lectura, escritura, context managers, modos, pathlib.
"""

import os

# --- Escribir archivo ---
with open("ejemplo.txt", "w", encoding="utf-8") as f:
    f.write("Linea 1\n")
    f.write("Linea 2\n")
    f.writelines(["Linea 3\n", "Linea 4\n"])

# --- Leer archivo completo ---
with open("ejemplo.txt", "r", encoding="utf-8") as f:
    contenido = f.read()
    print("Completo:", repr(contenido))

# --- Leer linea por linea ---
with open("ejemplo.txt", "r", encoding="utf-8") as f:
    for linea in f:
        print("Linea:", linea.strip())

# --- readline / readlines ---
with open("ejemplo.txt") as f:
    linea = f.readline()  # primera linea
    print("readline:", linea.strip())
    resto = f.readlines() # resto de lineas
    print("readlines:", [l.strip() for l in resto])

# --- Modos ---
# "r"  - lectura (default)
# "w"  - escritura (sobrescribe)
# "a"  - append (agrega al final)
# "x"  - creacion exclusiva (error si existe)
# "r+" - lectura y escritura
# "w+" - lectura y escritura (sobrescribe)
# "b"  - modo binario (rb, wb, ab)

# --- Binary ---
with open("ejemplo.bin", "wb") as f:
    f.write(b"datos binarios")

with open("ejemplo.bin", "rb") as f:
    data = f.read()
    print("Binario:", data)

# --- Modo append ---
with open("ejemplo.txt", "a", encoding="utf-8") as f:
    f.write("Linea agregada\n")

# --- Posicionamiento ---
with open("ejemplo.txt", "r") as f:
    print("Posicion:", f.tell())
    print(f.read(5))    # primeros 5 chars
    print("Posicion:", f.tell())
    f.seek(0)           # volver al inicio
    print("Despues de seek:", f.read(5))

# --- pathlib (moderno) ---
from pathlib import Path

ruta = Path("ejemplo.txt")
print(ruta.exists())          # True
print(ruta.is_file())         # True
print(ruta.name)              # "ejemplo.txt"
print(ruta.stem)              # "ejemplo"
print(ruta.suffix)            # ".txt"

# Operaciones comunes
# ruta.rename("nuevo.txt")
# ruta.unlink()  # eliminar archivo

# Leer/escribir con pathlib
Path("pathlib_ejemplo.txt").write_text("Python pathlib!", encoding="utf-8")
print(Path("pathlib_ejemplo.txt").read_text(encoding="utf-8"))

# --- Directorios ---
Path("mi_directorio").mkdir(exist_ok=True)
Path("mi_directorio/archivo.txt").write_text("contenido")

# Listar
for f in Path(".").iterdir():
    print(f.name)
    
# Glob
for py in Path(".").glob("*.py"):
    print(f"Python file: {py}")

# --- JSON ---
import json

datos = {"nombre": "Ana", "edad": 25, "lenguajes": ["Python", "JS"]}

with open("datos.json", "w") as f:
    json.dump(datos, f, indent=2)

with open("datos.json", "r") as f:
    recuperado = json.load(f)
    print("JSON recuperado:", recuperado)

# --- CSV ---
import csv

with open("datos.csv", "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["nombre", "edad", "ciudad"])
    writer.writerow(["Ana", 25, "Madrid"])
    writer.writerow(["Luis", 30, "Barcelona"])

with open("datos.csv", "r") as f:
    reader = csv.reader(f)
    for fila in reader:
        print(fila)

# --- Limpieza ---
import os
for f in ["ejemplo.txt", "ejemplo.bin", "pathlib_ejemplo.txt", 
           "datos.json", "datos.csv"]:
    if os.path.exists(f):
        os.remove(f)

# Eliminar directorio
import shutil
if Path("mi_directorio").exists():
    shutil.rmtree("mi_directorio")

if __name__ == "__main__":
    print("\nArchivos completado")
