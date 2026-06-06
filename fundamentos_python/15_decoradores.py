"""
FUNDAMENTO 15: Decoradores
==========================
Decoradores, functools.wraps, decoradores con argumentos, multiples.
"""

import functools
import time

# --- Decorador básico ---
def decorador_simple(func):
    def envoltura():
        print("Antes de llamar a la funcion")
        func()
        print("Despues de llamar a la funcion")
    return envoltura

@decorador_simple
def saludar():
    print("Hola!")

saludar()
# Antes de llamar a la funcion
# Hola!
# Despues de llamar a la funcion

# --- Decorador con argumentos de función ---
def decorador_log(func):
    def envoltura(*args, **kwargs):
        print(f"Llamando a {func.__name__} con args={args}, kwargs={kwargs}")
        resultado = func(*args, **kwargs)
        print(f"{func.__name__} retorno: {resultado}")
        return resultado
    return envoltura

@decorador_log
def suma(a, b):
    return a + b

suma(3, 5)

# --- functools.wraps (preserva metadatos) ---
def decorador_wraps(func):
    @functools.wraps(func)
    def envoltura(*args, **kwargs):
        """Envoltura del decorador."""
        print(f"Ejecutando {func.__name__}")
        return func(*args, **kwargs)
    return envoltura

@decorador_wraps
def ejemplo():
    """Documentacion de ejemplo."""
    pass

print(ejemplo.__name__)  # "ejemplo" (sin wraps daria "envoltura")
print(ejemplo.__doc__)   # "Documentacion de ejemplo."

# --- Decorador con argumentos ---
def repetir(n):
    def decorador(func):
        @functools.wraps(func)
        def envoltura(*args, **kwargs):
            for _ in range(n):
                resultado = func(*args, **kwargs)
            return resultado
        return envoltura
    return decorador

@repetir(3)
def decir_hola():
    print("Hola!")

decir_hola()  # "Hola!" x3

# --- Decorador de temporización ---
def medir_tiempo(func):
    @functools.wraps(func)
    def envoltura(*args, **kwargs):
        inicio = time.perf_counter()
        resultado = func(*args, **kwargs)
        fin = time.perf_counter()
        print(f"{func.__name__} tomó {fin - inicio:.6f}s")
        return resultado
    return envoltura

@medir_tiempo
def operacion_lenta():
    sum(range(10**6))

operacion_lenta()

# --- Múltiples decoradores ---
def mayusculas(func):
    @functools.wraps(func)
    def envoltura():
        return func().upper()
    return envoltura

def exclamacion(func):
    @functools.wraps(func)
    def envoltura():
        return func() + "!!!"
    return envoltura

@mayusculas
@exclamacion
def obtener_mensaje():
    return "hola mundo"

print(obtener_mensaje())  # "HOLA MUNDO!!!"

# El orden equivale a:
# obtener_mensaje = mayusculas(exclamacion(obtener_mensaje))

# --- Decorador como clase ---
class ContadorLlamadas:
    def __init__(self, func):
        functools.wraps(func)(self)
        self.func = func
        self.contador = 0
    
    def __call__(self, *args, **kwargs):
        self.contador += 1
        print(f"Llamada #{self.contador} a {self.func.__name__}")
        return self.func(*args, **kwargs)

@ContadorLlamadas
def decir_hola():
    print("Hola!")

decir_hola()
decir_hola()  # contador = 2

# --- Decorador que acepta argumentos opcionales ---
def debug(func=None, *, prefix="DEBUG"):
    if func is None:
        return lambda f: debug(f, prefix=prefix)
    
    @functools.wraps(func)
    def envoltura(*args, **kwargs):
        print(f"[{prefix}] {func.__name__}({args}, {kwargs})")
        return func(*args, **kwargs)
    return envoltura

@debug
def foo():
    pass

@debug(prefix="INFO")
def bar():
    pass

foo()
bar()

# --- Decorador de cache/memoization ---
def memoize(func):
    cache = {}
    
    @functools.wraps(func)
    def envoltura(*args):
        if args not in cache:
            cache[args] = func(*args)
        return cache[args]
    return envoltura

@memoize
def fibonacci(n):
    if n < 2:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)

print(fibonacci(35))  # 9227465 (rapido gracias al cache)

# También existe functools.lru_cache y functools.cache

if __name__ == "__main__":
    print(f"\nFibonacci(35): {fibonacci(35)}")
