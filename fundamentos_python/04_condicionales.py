"""
FUNDAMENTO 04: Condicionales
============================
if, elif, else, match (3.10+), operador ternario, cortocircuito.
"""

# --- if / elif / else ---
edad = 18

if edad < 12:
    print("Niño")
elif edad < 18:
    print("Adolescente")
elif edad < 65:
    print("Adulto")
else:
    print("Adulto mayor")

# --- Múltiples condiciones ---
usuario = "admin"
password = "1234"

if usuario == "admin" and password == "1234":
    print("Acceso concedido")

# --- Anidamiento ---
punto = 85
if punto >= 60:
    if punto >= 90:
        print("Excelente")
    else:
        print("Aprobado")
else:
    print("Reprobado")

# --- Operador ternario ---
edad = 20
mensaje = "Mayor" if edad >= 18 else "Menor"
print(mensaje)

# --- Cortocircuito (short-circuit) ---
x = None
valor = x or "valor por defecto"
print(valor)  # "valor por defecto"

# --- Todos los valores son truthy/falsy ---
# Falsy: False, None, 0, 0.0, "" (vacio), [], {}, set(), range(0)
# Truthy: todo lo demas

if []:  # falsy
    print("No se ejecuta")
if [1]:  # truthy
    print("Se ejecuta")

# --- match (Python 3.10+) ---
codigo = 404

match codigo:
    case 200:
        print("OK")
    case 201 | 202:
        print("Creado")
    case 400:
        print("Bad Request")
    case 404:
        print("Not Found")
    case _:
        print("Desconocido")

# --- match con patrones avanzados ---
punto = (0, 5)
match punto:
    case (0, 0):
        print("Origen")
    case (0, y):
        print(f"En eje Y: {y}")
    case (x, 0):
        print(f"En eje X: {x}")
    case (x, y):
        print(f"Posición: {x},{y}")

if __name__ == "__main__":
    print("\nTernario:", mensaje)
    print("Cortocircuito:", valor)
