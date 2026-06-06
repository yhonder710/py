"""
FUNDAMENTO 11: Módulos y Paquetes
=================================
Importación, creación de módulos, __name__, paquetes.
"""

# ============================
# I M P O R T A C I O N E S
# ============================

# Importar modulo completo
import math
print(math.sqrt(16))  # 4.0

# Importar funciones especificas
from math import pi, sin, cos
print(pi)    # 3.141592...
print(sin(0))  # 0.0

# Importar con alias
import math as m
print(m.floor(3.7))  # 3

from math import factorial as fact
print(fact(5))  # 120

# Importar todo (NO recomendado)
# from math import *

# --- Importar desde otros archivos ---
# Si existe utilidades.py en el mismo directorio:
# import utilidades
# from utilidades import funcion_util

# --- Ver path de busqueda ---
import sys
print(sys.path[:3])  # primeros directorios de busqueda

# --- Añadir path ---
# sys.path.append("/ruta/a/mi/modulo")

# ============================
# __name__ == "__main__"
# ============================

# Este patron permite que un archivo sea
# tanto modulo importable como script ejecutable:
# python 11_modulos_paquetes.py   -> ejecuta el bloque
# from 11_modulos_paquetes import *  -> NO ejecuta el bloque

# ============================
# M O D U L O   P R O P I O
# ============================

# Crear archivo mi_modulo.py:
# def saludar(nombre):
#     return f"Hola, {nombre}!"
#
# PI = 3.1416

# Importarlo:
# import mi_modulo
# print(mi_modulo.saludar("Ana"))
# print(mi_modulo.PI)

# ============================
# P A Q U E T E S
# ============================

# Estructura:
# mi_paquete/
#   __init__.py   (puede estar vacio o contener imports)
#   modulo_a.py
#   modulo_b.py

# __init__.py puede tener:
# from .modulo_a import funcion_a
# from .modulo_b import funcion_b

# Importar el paquete:
# import mi_paquete
# mi_paquete.funcion_a()

# o importar modulo especifico:
# from mi_paquete import modulo_a

# ============================
# __all__
# ============================

# En __init__.py o modulo:
# __all__ = ["funcion_publica", "ClasePublica"]
# Controla que se exporta con "from modulo import *"

# ============================
# M O D U L O S   E S T A N D A R
# ============================

import os
import sys
import json
import datetime
import random
import re
import collections
import itertools
import functools
import pathlib

# --- os ---
print(os.getcwd())           # directorio actual
# os.listdir(".")            # listar archivos
# os.path.join("dir", "file.py")

# --- sys ---
print(sys.version)           # version de python
# sys.argv                   # argumentos CLI
# sys.exit(0)                # salir

# --- json ---
datos = {"nombre": "Ana", "edad": 25}
json_str = json.dumps(datos, indent=2)
print(json_str)
recuperado = json.loads(json_str)
print(recuperado["nombre"])  # Ana

# --- random ---
print(random.randint(1, 10))   # entero aleatorio
print(random.choice(["a", "b", "c"]))  # elige al azar
print(random.sample(range(100), 3))    # muestra sin repeticion

# --- datetime ---
ahora = datetime.datetime.now()
print(ahora.strftime("%Y-%m-%d %H:%M"))

# ============================
# P A R T E   P R A C T I C A
# ============================

# Crear mini modulo inline para demostracion
import types

modulo_ejemplo = types.ModuleType("ejemplo")
modulo_ejemplo.saludar = lambda n: f"Hola, {n}!"
print(modulo_ejemplo.saludar("Test"))

if __name__ == "__main__":
    print(f"\n{__name__} ejecutado directamente")
    print(f"Random test: {random.random()}")
