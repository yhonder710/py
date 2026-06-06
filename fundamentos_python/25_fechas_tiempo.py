"""
FUNDAMENTO 25: Fechas y Tiempo
===============================
datetime, date, time, timedelta, timezone, strftime/strptime.
"""

import datetime
import time
from datetime import date, datetime, timedelta, timezone

# ============================
# D A T E   (solo fecha)
# ============================

# Fecha actual
hoy = date.today()
print(f"Hoy: {hoy}")                     # 2026-05-28
print(f"Año: {hoy.year}, Mes: {hoy.month}, Día: {hoy.day}")
print(f"Día de la semana: {hoy.weekday()}")  # lunes=0, domingo=6
print(f"Día de la semana (ISO): {hoy.isoweekday()}")  # lunes=1, domingo=7

# Crear fecha específica
fecha = date(2024, 12, 25)
print(f"Navidad: {fecha}")

# ============================
# D A T E T I M E   (fecha + hora)
# ============================

# Ahora
now = datetime.now()
print(f"Ahora: {now}")                     # 2026-05-28 10:30:00.123456
print(f"Hora: {now.hour}:{now.minute}:{now.second}")

# Datetime con timezone
utc_ahora = datetime.now(timezone.utc)
print(f"UTC: {utc_ahora}")

# Crear datetime específico
dt = datetime(2024, 1, 15, 14, 30, 0, 0)
print(f"Evento: {dt}")

# ============================
# T I M E D E L T A   (duración)
# ============================

# Diferencia entre fechas
delta = date(2025, 1, 1) - date(2024, 1, 1)
print(f"Días entre años: {delta.days}")  # 366 (bisiesto?)

# Crear timedelta
una_semana = timedelta(weeks=1)
tres_dias = timedelta(days=3)
dos_horas = timedelta(hours=2)

# Operaciones con fechas
fecha_futura = hoy + una_semana
print(f"Próxima semana: {fecha_futura}")

hace_5_dias = datetime.now() - timedelta(days=5)
print(f"Hace 5 días: {hace_5_dias}")
print(f"Hace 5 días (date): {hace_5_dias.date()}")

# timedelta con horas/minutos/segundos
duracion = timedelta(hours=2, minutes=30, seconds=15)
print(f"Duración: {duracion}")
print(f"Total segundos: {duracion.total_seconds()}")  # 9015.0

# Diferencia entre datetimes
inicio = datetime(2024, 1, 1, 10, 0, 0)
fin = datetime(2024, 1, 1, 15, 30, 0)
diferencia = fin - inicio
print(f"Diferencia: {diferencia}")                     # 5:30:00
print(f"Horas: {diferencia.total_seconds() / 3600}")  # 5.5

# ============================
# T I M E   (solo hora)
# ============================

hora = datetime.time(now)
print(f"Hora actual: {hora}")

hora_especifica = datetime.time(14, 30, 0)
print(f"Hora específica: {hora_especifica}")

# ============================
# T I M E Z O N E
# ============================

from datetime import timezone, timedelta as tz_delta

# Zonas horarias manuales
utc = timezone.utc
est = timezone(tz_delta(hours=-5))  # UTC-5

dt_utc = datetime.now(utc)
dt_est = dt_utc.astimezone(est)
print(f"UTC: {dt_utc}")
print(f"EST: {dt_est}")

# Para zonas completas, usar biblioteca externa: pytz o zoneinfo (3.9+)
# from zoneinfo import ZoneInfo
# dt = datetime.now(ZoneInfo("America/Mexico_City"))

# ============================
# S T R F T I M E   (formatear)
# ============================

ahora = datetime.now()

# Códigos comunes:
# %Y - año (4 dígitos)
# %y - año (2 dígitos)
# %m - mes (01-12)
# %d - día (01-31)
# %H - hora (00-23)
# %I - hora (12h)
# %M - minuto
# %S - segundo
# %p - AM/PM
# %A - día de la semana completo
# %B - mes completo
# %c - fecha y hora local

print(ahora.strftime("%Y-%m-%d %H:%M:%S"))           # 2026-05-28 10:30:00
print(ahora.strftime("%d/%m/%Y"))                     # 28/05/2026
print(ahora.strftime("%A, %d de %B de %Y"))           # Thursday, 28 de May de 2026
print(ahora.strftime("%I:%M %p"))                     # 10:30 AM

# ============================
# S T R P T I M E   (parsear)
# ============================

fecha_str = "2024-12-25 15:30:00"
fecha_parseada = datetime.strptime(fecha_str, "%Y-%m-%d %H:%M:%S")
print(f"Parseada: {fecha_parseada}")

# Parsear formato ISO
iso_str = "2024-12-25T15:30:00"
from datetime import datetime as dt_parse
# parseado = dt_parse.fromisoformat(iso_str)  # Python 3.7+
# print(parseado)

# ============================
# T I M E   (módulo)
# ============================

print(f"Timestamp actual: {time.time()}")      # segundos desde epoch
print(f"Tiempo local: {time.ctime()}")         # string legible

# time.sleep
print("Esperando...")
time.sleep(0.5)
print("Listo")

# Medir tiempo de ejecución
inicio = time.perf_counter()
sum(range(10**6))
fin = time.perf_counter()
print(f"Tiempo: {fin - inicio:.6f}s")

# ============================
# C A L E N D A R
# ============================

import calendar

print(calendar.month(2026, 5))  # calendario del mes

# Días de la semana
print(calendar.day_name[0])     # Monday
print(calendar.month_name[1])   # January

# Verificar año bisiesto
print(f"2024 bisiesto: {calendar.isleap(2024)}")  # True
print(f"2026 bisiesto: {calendar.isleap(2026)}")  # False

# Iterar sobre fechas de un mes
cal = calendar.Calendar()
for dia in cal.itermonthdates(2026, 5):
    if dia.month == 5:
        print(dia, end=" | ")
print()

# ============================
# E J E M P L O S   P R Á C T I C O S
# ============================

# 1. Calcular edad
def calcular_edad(fecha_nac: date) -> int:
    hoy = date.today()
    edad = hoy.year - fecha_nac.year
    if (hoy.month, hoy.day) < (fecha_nac.month, fecha_nac.day):
        edad -= 1
    return edad

nacimiento = date(1990, 6, 15)
print(f"Edad: {calcular_edad(nacimiento)}")  # ~35-36

# 2. Primer y último día del mes
def primer_ultimo_dia_mes(anio, mes):
    primer = date(anio, mes, 1)
    if mes == 12:
        ultimo = date(anio + 1, 1, 1) - timedelta(days=1)
    else:
        ultimo = date(anio, mes + 1, 1) - timedelta(days=1)
    return primer, ultimo

p, u = primer_ultimo_dia_mes(2026, 5)
print(f"Mes 5: {p} -> {u}")

# 3. Días hábiles entre dos fechas
def dias_habiles(inicio, fin):
    habiles = 0
    actual = inicio
    while actual <= fin:
        if actual.weekday() < 5:  # lunes-viernes
            habiles += 1
        actual += timedelta(days=1)
    return habiles

print(f"Días hábiles en Mayo 2026: {dias_habiles(date(2026,5,1), date(2026,5,31))}")

if __name__ == "__main__":
    print(f"\nFecha actual: {hoy}")
    print(f"Timestamp: {time.time():.0f}")
