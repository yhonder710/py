"""
FUNDAMENTO 17: Context Managers (Manejadores de Contexto)
========================================================
with, __enter__/__exit__, contextlib, contextmanager.
"""

import contextlib

# --- Uso básico con archivos ---
with open("contexto_ejemplo.txt", "w") as f:
    f.write("Ejemplo de context manager")

# El archivo se cierra automáticamente al salir del bloque

# --- Implementar con clase (__enter__ / __exit__) ---
class ManejadorArchivo:
    def __init__(self, nombre, modo):
        self.nombre = nombre
        self.modo = modo
        self.archivo = None
    
    def __enter__(self):
        print(f"Abriendo {self.nombre}")
        self.archivo = open(self.nombre, self.modo)
        return self.archivo
    
    def __exit__(self, exc_type, exc_val, exc_tb):
        print(f"Cerrando {self.nombre}")
        if self.archivo:
            self.archivo.close()
        # Retornar False para propagar excepciones
        # Retornar True para suprimir excepciones
        return False

with ManejadorArchivo("contexto_ejemplo.txt", "r") as archivo:
    contenido = archivo.read()
    print(f"Contenido: {contenido}")

# --- Manejar excepciones en __exit__ ---
class SupresorError:
    def __enter__(self):
        return self
    
    def __exit__(self, exc_type, exc_val, exc_tb):
        if exc_type is ValueError:
            print(f"Error suprimido: {exc_val}")
            return True  # suprime la excepcion
        return False  # no suprime

with SupresorError():
    raise ValueError("Este error será suprimido")
print("Continuamos ejecutando...")

# --- contextmanager decorator (@contextlib.contextmanager) ---
@contextlib.contextmanager
def manejador_archivo(nombre, modo):
    """Versión con decorador (mas concisa)."""
    print(f"Abriendo {nombre}")
    archivo = open(nombre, modo)
    try:
        yield archivo
    finally:
        print(f"Cerrando {nombre}")
        archivo.close()

with manejador_archivo("contexto_ejemplo.txt", "r") as archivo:
    print(archivo.read())

# --- Temporizador con contextmanager ---
import time

@contextlib.contextmanager
def temporizador(nombre=""):
    inicio = time.perf_counter()
    try:
        yield
    finally:
        fin = time.perf_counter()
        print(f"{nombre}: {fin - inicio:.4f}s")

with temporizador("Operación lenta"):
    time.sleep(0.1)
    print("Trabajo realizado")

# --- Redireccionar salida temporal ---
import sys
from io import StringIO

@contextlib.contextmanager
def capturar_stdout():
    old_stdout = sys.stdout
    sys.stdout = StringIO()
    try:
        yield sys.stdout
    finally:
        sys.stdout = old_stdout

with capturar_stdout() as salida:
    print("Este texto no se ve")
    print("Tampoco este")
texto_capturado = salida.getvalue()
print(f"Capturado: {texto_capturado.strip()}")

# --- Múltiples context managers ---
with open("archivo_a.txt", "w") as a, open("archivo_b.txt", "w") as b:
    a.write("Contenido A")
    b.write("Contenido B")

# Equivalente a:
with open("archivo_a.txt", "w") as a:
    with open("archivo_b.txt", "w") as b:
        pass

# --- ExitStack (manejo dinámico) ---
with contextlib.ExitStack() as stack:
    archivos = [
        stack.enter_context(open(f"archivo_{i}.txt", "w"))
        for i in range(3)
    ]
    for i, f in enumerate(archivos):
        f.write(f"Archivo {i}")

# --- suppress (contextlib) ---
with contextlib.suppress(FileNotFoundError):
    with open("no_existe.txt"):
        pass  # no lanza error

# --- redirect_stdout / redirect_stderr ---
with open("salida.log", "w") as f:
    with contextlib.redirect_stdout(f):
        print("Esto va al archivo, no a la consola")

# --- closing (asegurar que se llame .close()) ---
from contextlib import closing
import urllib.request

# with closing(urllib.request.urlopen("https://python.org")) as pagina:
#     contenido = pagina.read()

# --- nullcontext (no-op context manager) ---
from contextlib import nullcontext

def procesar_archivo(nombre=None):
    ctx = open(nombre) if nombre else nullcontext()
    with ctx as recurso:
        print(f"Recurso: {recurso}")

procesar_archivo()  # Recurso: None (sin archivo)

# --- Limpieza ---
import os
for f in os.listdir("."):
    if f.startswith("archivo_") or f.startswith("contexto_"):
        os.remove(f)

if __name__ == "__main__":
    print("\nContext managers completado")
