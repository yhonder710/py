"""
FUNDAMENTO 23: Propiedades (@property)
======================================
@property, @setter, @deleter, property(), cached_property.
"""

# --- Problema: getters/setters estilo Java ---
class TemperaturaJava:
    def __init__(self, celsius):
        self._celsius = celsius
    
    def get_celsius(self):
        return self._celsius
    
    def set_celsius(self, valor):
        if valor < -273.15:
            raise ValueError("Temperatura por debajo del cero absoluto")
        self._celsius = valor

t = TemperaturaJava(25)
print(t.get_celsius())
t.set_celsius(30)

# --- Solución Python: @property ---
class Temperatura:
    def __init__(self, celsius=0):
        self._celsius = celsius
    
    @property
    def celsius(self):
        """Getter - se accede como atributo."""
        return self._celsius
    
    @celsius.setter
    def celsius(self, valor):
        """Setter - validación al asignar."""
        if valor < -273.15:
            raise ValueError("Temperatura por debajo del cero absoluto")
        self._celsius = valor
    
    @celsius.deleter
    def celsius(self):
        """Deleter - se ejecuta con 'del obj.celsius'."""
        print("Eliminando temperatura...")
        del self._celsius
    
    # Propiedad derivada (calculada)
    @property
    def fahrenheit(self):
        return (self._celsius * 9/5) + 32
    
    @fahrenheit.setter
    def fahrenheit(self, valor):
        self._celsius = (valor - 32) * 5/9
    
    # Propiedad de solo lectura (sin setter)
    @property
    def es_helada(self):
        return self._celsius <= 0

t = Temperatura(25)
print(t.celsius)       # 25 (accede como atributo, no como método)
t.celsius = 30         # usa el setter
print(t.celsius)       # 30

# Propiedad derivada
print(t.fahrenheit)    # 86.0
t.fahrenheit = 212     # usa el setter de fahrenheit
print(t.celsius)       # 100.0

# Propiedad de solo lectura
print(t.es_helada)     # False
# t.es_helada = True  # AttributeError!

# t.celsius = -300     # ValueError!

# --- property() como función ---
class Rectangulo:
    def __init__(self, ancho, alto):
        self._ancho = ancho
        self._alto = alto
    
    def _get_area(self):
        return self._ancho * self._alto
    
    def _set_area(self, valor):
        raise AttributeError("El área no se puede asignar directamente")
    
    def _del_area(self):
        print("No se puede eliminar el área")
    
    area = property(_get_area, _set_area, _del_area, "Área del rectángulo")

r = Rectangulo(5, 3)
print(r.area)  # 15

# --- Atributo privado con @property (encapsulación real) ---
class Usuario:
    def __init__(self, nombre, email):
        self.nombre = nombre
        self._email = None
        self.email = email  # usa el setter
    
    @property
    def email(self):
        return self._email
    
    @email.setter
    def email(self, valor):
        if "@" not in valor:
            raise ValueError("Email inválido")
        self._email = valor
    
    @property
    def dominio(self):
        """Propiedad de solo lectura derivada."""
        return self._email.split("@")[1] if self._email else ""

u = Usuario("Ana", "ana@mail.com")
print(u.email)      # ana@mail.com
print(u.dominio)    # mail.com
# u.email = "invalido"  # ValueError!

# --- cached_property (Python 3.8+) ---
from functools import cached_property

class Calculo:
    def __init__(self, n):
        self.n = n
    
    @cached_property
    def factorial(self):
        """Calcula solo una vez, cachea el resultado."""
        print(f"Calculando factorial de {self.n}...")
        import math
        return math.factorial(self.n)

c = Calculo(10)
print(c.factorial)  # Calcula y cachea
print(c.factorial)  # Usa cache (no se vuelve a calcular)
print(c.factorial)  # Usa cache

# --- @property con validación más compleja ---
class Cuenta:
    def __init__(self, titular, saldo=0):
        self.titular = titular
        self._saldo = saldo
    
    @property
    def saldo(self):
        return self._saldo
    
    @saldo.setter
    def saldo(self, valor):
        if valor < 0:
            raise ValueError("El saldo no puede ser negativo")
        self._saldo = valor
    
    def depositar(self, monto):
        self.saldo += monto  # usa el setter
    
    def retirar(self, monto):
        if monto > self.saldo:
            raise ValueError("Saldo insuficiente")
        self.saldo -= monto  # usa el setter

cuenta = Cuenta("Ana", 1000)
cuenta.depositar(500)
print(cuenta.saldo)  # 1500
# cuenta.saldo = -100  # ValueError!

if __name__ == "__main__":
    print(f"\nTemperatura final: {t.celsius}°C / {t.fahrenheit}°F")
    print(f"Cuenta: {cuenta.titular} - ${cuenta.saldo}")
