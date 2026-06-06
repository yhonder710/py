"""
FUNDAMENTO 12: Excepciones
=========================
try/except/else/finally, raise, excepciones personalizadas.
"""

# --- Try/except basico ---
try:
    resultado = 10 / 0
except ZeroDivisionError:
    print("Error: division por cero")

# --- Capturar multiples excepciones ---
try:
    num = int(input("Ingresa un numero: "))
    resultado = 10 / num
except ValueError:
    print("Error: no es un numero valido")
except ZeroDivisionError:
    print("Error: no se puede dividir por cero")

# --- Capturar varias en un except ---
try:
    x = [1, 2, 3]
    print(x[10])
    print(10 / 0)
except (IndexError, ZeroDivisionError) as e:
    print(f"Error capturado: {type(e).__name__}: {e}")

# --- else y finally ---
try:
    archivo = open("archivo.txt", "r")
    contenido = archivo.read()
except FileNotFoundError:
    print("Archivo no encontrado")
else:
    print("Archivo leido exitosamente")
    print(contenido)
finally:
    print("Esto se ejecuta SIEMPRE")
    # cerrar recursos aqui

# --- raise (lanzar excepcion) ---
def validar_edad(edad):
    if edad < 0:
        raise ValueError("La edad no puede ser negativa")
    if edad > 150:
        raise ValueError("Edad no realista")
    return True

try:
    validar_edad(-5)
except ValueError as e:
    print(f"Validacion: {e}")

# --- Re-raise ---
try:
    try:
        raise ValueError("Error interno")
    except ValueError:
        print("Logeando error...")
        raise  # re-lanza la misma excepcion
except ValueError as e:
    print(f"Capturado de nuevo: {e}")

# --- Excepciones personalizadas ---
class MiError(Exception):
    """Excepcion personalizada base."""
    pass

class SaldoInsuficienteError(MiError):
    def __init__(self, saldo, monto):
        self.saldo = saldo
        self.monto = monto
        super().__init__(f"Saldo insuficiente: ${saldo}, necesitas ${monto}")

    def __str__(self):
        return f"Faltan ${self.monto - self.saldo}"

def retirar(saldo, monto):
    if monto > saldo:
        raise SaldoInsuficienteError(saldo, monto)
    return saldo - monto

try:
    retirar(100, 150)
except SaldoInsuficienteError as e:
    print(e)  # Faltan $50

# --- catch all (evitar en produccion) ---
try:
    1 / 0
except Exception as e:
    print(f"Error generico: {type(e).__name__}")

# --- assert (para debugging) ---
x = 5
assert x > 0, "x debe ser positivo"
# assert x < 0, "Esto lanza AssertionError"

# --- Contexto con excepciones (raise ... from) ---
try:
    int("no es numero")
except ValueError as e:
    raise RuntimeError("Fallo al procesar") from e

# --- EAFP vs LBYL ---
# EAFP: Easier to Ask for Forgiveness than Permission
# LBYL: Look Before You Leap

# EAFP (estilo Pythonico)
try:
    resultado = 10 / x
except ZeroDivisionError:
    resultado = float("inf")

# LBYL (menos comun en Python)
if x != 0:
    resultado = 10 / x
else:
    resultado = float("inf")

if __name__ == "__main__":
    print("\nEjemplo de excepciones completado")
