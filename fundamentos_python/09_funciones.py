"""
FUNDAMENTO 09: Funciones
========================
Definición, parámetros, retorno, lambda, docstrings, decoradores básicos.
"""

# --- Definición básica ---
def saludar(nombre):
    """Saluda a una persona."""
    return f"Hola, {nombre}!"

print(saludar("Ana"))

# --- Parámetros ---

# Posicionales
def suma(a, b, c):
    return a + b + c

print(suma(1, 2, 3))

# Con valor por defecto
def presentarse(nombre, saludo="Hola"):
    print(f"{saludo}, soy {nombre}")

presentarse("Ana")
presentarse("Luis", "Hey")

# Keyword arguments
presentarse(saludo="Buenas", nombre="Eva")

# *args (tupla de argumentos posicionales)
def sumar_todo(*args):
    return sum(args)

print(sumar_todo(1, 2, 3, 4, 5))

# **kwargs (dict de argumentos nombrados)
def mostrar_info(**kwargs):
    for clave, valor in kwargs.items():
        print(f"{clave}: {valor}")

mostrar_info(nombre="Ana", edad=25, ciudad="Madrid")

# Combinados: posicionales, *args, defaults, **kwargs
def funcion_completa(a, b, *args, c=10, **kwargs):
    print(f"a={a}, b={b}, args={args}, c={c}, kwargs={kwargs}")

funcion_completa(1, 2, 3, 4, c=20, x=99, y=200)

# --- Solo keyword arguments (despues de *) ---
def configurar(*, host, port, debug=False):
    print(f"Conectando a {host}:{port} (debug={debug})")

configurar(host="localhost", port=8080, debug=True)
# configurar("localhost", 8080)  # ERROR!

# --- Type hints ---
def multiplicar(a: int, b: int) -> int:
    return a * b

# --- Docstrings ---
def funcion_ejemplo():
    """Documentación de la función.
    
    Puede tener múltiples líneas.
    
    Returns:
        str: Un texto de ejemplo.
    """
    return "ejemplo"

# --- Anotaciones adicionales ---
def proceso(nombre: str, veces: int = 1) -> list[str]:
    return [nombre] * veces

# --- Funciones anidadas (closures) ---
def crear_multiplicador(factor):
    def multiplicar(x):
        return x * factor
    return multiplicar

por_dos = crear_multiplicador(2)
por_tres = crear_multiplicador(3)
print(por_dos(5))   # 10
print(por_tres(5))  # 15

# --- Lambda ---
doble = lambda x: x * 2
print(doble(4))  # 8

# Lambda tipica con sorted
puntos = [(1, 5), (3, 2), (2, 8)]
ordenados = sorted(puntos, key=lambda p: p[1])
print(ordenados)  # [(3, 2), (1, 5), (2, 8)]

# --- Recursividad ---
def factorial(n):
    return 1 if n <= 1 else n * factorial(n - 1)

print(factorial(5))  # 120

# --- Función como objeto de primera clase ---
def gritar(texto):
    return texto.upper()

def susurrar(texto):
    return texto.lower()

def formatear(texto, funcion):
    return funcion(texto)

print(formatear("Hola", gritar))     # HOLA
print(formatear("Hola", susurrar))   # hola

# --- Decorador simple ---
def decorador(func):
    def envoltura(*args, **kwargs):
        print("Antes de la función")
        resultado = func(*args, **kwargs)
        print("Después de la función")
        return resultado
    return envoltura

@decorador
def saludo(nombre):
    print(f"Hola, {nombre}")

saludo("Ana")

if __name__ == "__main__":
    print(f"\nFactorial de 5: {factorial(5)}")
    print(f"Lambda doble: {doble(10)}")
