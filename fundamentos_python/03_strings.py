"""
FUNDAMENTO 03: Strings
======================
Cadenas de texto, métodos, formateo, f-strings.
"""

# --- Creación ---
s1 = "comillas dobles"
s2 = 'comillas simples'
s3 = """texto
multilínea"""
s4 = '''también multilínea'''

# --- Caracteres especiales ---
print("Salto\nde línea")      # \n
print("Tabulador:\t texto")   # \t
print("Barra invertida: \\")  # \\
print("Comillas: \"")         # \"
print("Ruta raw: C:\\Users\\")  # mejor con raw string
print(r"Ruta raw: C:\Users")  # raw string (ignora escapes)

# --- Indexación y slicing ---
texto = "Python"
print(texto[0])    # P
print(texto[-1])   # n
print(texto[1:4])  # yth  [inicio:fin:paso]
print(texto[:3])   # Pyt
print(texto[3:])   # hon
print(texto[::-1]) # nohtyP (invertir)

# --- Métodos principales ---
msg = "  Hola Mundo  "
print(msg.lower())       # "  hola mundo  "
print(msg.upper())       # "  HOLA MUNDO  "
print(msg.strip())       # "Hola Mundo" (sin espacios)
print(msg.replace("Mundo", "Python"))  # "  Hola Python  "

texto = "python,programacion,ejemplo"
print(texto.split(","))   # ['python', 'programacion', 'ejemplo']
print(" ".join(["a", "b", "c"]))  # "a b c"

print("Hola".startswith("Ho"))  # True
print("Hola".endswith("la"))    # True
print("123".isdigit())          # True
print("abc".isalpha())          # True

# --- F-strings (Python 3.6+) ---
nombre, edad = "Ana", 25
print(f"Hola, {nombre}, tienes {edad} años")
print(f"{nombre:>10}")   # alinear derecha
print(f"{nombre:<10}")   # alinear izquierda
print(f"{nombre:^10}")   # centrar
print(f"{3.1415926:.2f}")  # 3.14
print(f"{255:#x}")       # 0xff (hexadecimal)
print(f"{1000:,}")       # 1,000 (separador miles)

# --- Formateo estilo % y .format() ---
print("Hola %s, tienes %d" % (nombre, edad))
print("Hola {}, tienes {}".format(nombre, edad))

# --- Cadenas inmutables ---
s = "hola"
# s[0] = "H"  # ERROR: las strings son inmutables
s = "H" + s[1:]  # crear nueva

if __name__ == "__main__":
    print(f"\nOriginal: '{msg.strip()}'")
    print("Slicing:", texto[::-1])
