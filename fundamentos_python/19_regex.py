"""
FUNDAMENTO 19: Expresiones Regulares (regex)
============================================
Módulo re, búsqueda, coincidencia, sustitución, flags.
"""

import re

# --- Búsqueda básica ---
texto = "La lluvia en Sevilla es una maravilla"
patron = r"lluvia"

# search() - primera coincidencia en cualquier parte
match = re.search(patron, texto)
if match:
    print(f"Encontrado: {match.group()} en pos {match.start()}-{match.end()}")

# --- match() - solo al inicio ---
print(re.match(r"La", texto))       # Match (empieza con "La")
print(re.match(r"lluvia", texto))   # None (no empieza con "lluvia")

# --- findall() - todas las coincidencias ---
patron = r"illa"
print(re.findall(patron, texto))  # ['illa', 'illa']

# --- finditer() - iterador de matches ---
for m in re.finditer(r"\w+", texto):
    print(m.group(), end=" | ")
print()

# --- split() - dividir por patrón ---
print(re.split(r"\s+", "uno  dos   tres"))  # ['uno', 'dos', 'tres']

# --- sub() - sustituir ---
print(re.sub(r"maravilla", "hermosura", texto))

# --- sub() con función ---
def mayusculas(match):
    return match.group(0).upper()

print(re.sub(r"\b\w{5}\b", mayusculas, texto))

# --- Caracteres especiales ---
# .  - cualquier caracter excepto \n
# \d - digito [0-9]
# \w - palabra [a-zA-Z0-9_]
# \s - espacio, tab, newline
# \b - frontera de palabra
# ^  - inicio de cadena
# $  - fin de cadena

# Ejemplos
print(re.findall(r"\d+", "abc123def456"))     # ['123', '456']
print(re.findall(r"\w+", "hola-mundo_123"))   # ['hola', 'mundo_123']
print(re.findall(r"\s+", "a  b\tc"))          # ['  ', '\t']

# --- Cuantificadores ---
# *  - 0 o más
# +  - 1 o más
# ?  - 0 o 1
# {n} - exactamente n
# {n,} - n o más
# {n,m} - entre n y m

print(re.findall(r"a+", "aaabcaa"))      # ['aaa', 'aa']
print(re.findall(r"a?", "aaabc"))        # ['a', 'a', 'a', '', '', '']
print(re.findall(r"\d{2,4}", "1 12 123 1234 12345"))
# ['12', '123', '1234', '1234']

# --- Grupos ---
fecha = "2024-05-28"
patron = r"(\d{4})-(\d{2})-(\d{2})"
match = re.search(patron, fecha)
if match:
    print(f"Año: {match.group(1)}")    # 2024
    print(f"Mes: {match.group(2)}")    # 05
    print(f"Día: {match.group(3)}")    # 28
    print(f"Completo: {match.group(0)}")  # 2024-05-28

# --- Grupos con nombre ---
patron = r"(?P<year>\d{4})-(?P<month>\d{2})-(?P<day>\d{2})"
match = re.search(patron, fecha)
print(f"Año (named): {match.group('year')}")
print(f"Mes (named): {match.group('month')}")
print(f"Día (named): {match.group('day')}")
print(match.groupdict())  # {'year': '2024', 'month': '05', 'day': '28'}

# --- Grupos no capturadores (?: ) ---
texto = "abc123def456"
# (?:abc) no crea un grupo de captura
print(re.findall(r"(?:\d+)\w+", texto))  # ['123def']

# --- Lookahead / Lookbehind ---
# (?=...) - positive lookahead
# (?!...) - negative lookahead
# (?<=...) - positive lookbehind
# (?<!...) - negative lookbehind

texto = "precio: 100€, descuento: 20€"
print(re.findall(r"\d+(?=€)", texto))     # ['100', '20'] (lookahead)
print(re.findall(r"(?<=: )\d+", texto))   # ['100'] (lookbehind)

# --- Flags ---
# re.IGNORECASE / re.I - ignorar mayusculas/minusculas
# re.MULTILINE / re.M - ^ y $ por linea
# re.DOTALL / re.S - . coincide con \n
# re.VERBOSE / re.X - espacios comentados ignorados

texto = "Python\npython\nPYTHON"
print(re.findall(r"python", texto, re.IGNORECASE))  # 3 matches

# --- Compilar expresiones regulares ---
patron_compilado = re.compile(r"\d{3}-\d{2}-\d{4}")
textos = ["123-45-6789", "no", "987-65-4321"]
for t in textos:
    if patron_compilado.search(t):
        print(f"SSN encontrado en: {t}")

# --- Patrón común: validar email ---
email_patron = r"^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$"
emails = ["user@example.com", "invalid", "user@.com"]
for email in emails:
    if re.match(email_patron, email):
        print(f"Email válido: {email}")
    else:
        print(f"Email inválido: {email}")

# --- Patrón común: URLs ---
url_patron = r"https?://(?:www\.)?\w+\.\w+(?:/\S*)?"
texto = "Visita https://www.python.org o http://example.com"
print(re.findall(url_patron, texto))

if __name__ == "__main__":
    print("\nRegex completado")
