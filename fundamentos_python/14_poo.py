"""
FUNDAMENTO 14: Programación Orientada a Objetos (POO)
=====================================================
Clases, herencia, polimorfismo, encapsulación, métodos especiales.
"""

# --- Clase básica ---
class Perro:
    # Variable de clase (compartida por todas las instancias)
    especie = "Canis familiaris"
    
    # Constructor
    def __init__(self, nombre, edad):
        self.nombre = nombre  # atributo de instancia
        self.edad = edad
    
    # Método de instancia
    def ladrar(self):
        return f"{self.nombre} dice: Guau!"
    
    def __str__(self):
        return f"{self.nombre} ({self.edad} años)"

# Instanciar
mi_perro = Perro("Rex", 3)
print(mi_perro.ladrar())       # Rex dice: Guau!
print(mi_perro.especie)        # Canis familiaris
print(Perro.especie)           # Canis familiaris

# --- Atributos dinámicos ---
mi_perro.color = "marrón"  # se puede agregar sobre la marcha

# --- Encapsulación (convención) ---
class CuentaBancaria:
    def __init__(self, titular, saldo):
        self.titular = titular
        self._saldo = saldo      # "protegido" por convención
        self.__pin = "1234"      # "privado" (name mangling)
    
    def depositar(self, monto):
        if monto > 0:
            self._saldo += monto
    
    def retirar(self, monto):
        if 0 < monto <= self._saldo:
            self._saldo -= monto
            return monto
        return 0
    
    def mostrar_saldo(self):
        return self._saldo

cuenta = CuentaBancaria("Ana", 1000)
cuenta.depositar(500)
print(cuenta.mostrar_saldo())  # 1500
print(cuenta._saldo)           # accesible (pero por convencion no se debe)
# print(cuenta.__pin)          # AttributeError (name mangling)
print(cuenta._CuentaBancaria__pin)  # asi se accede (no recomendado)

# --- Herencia ---
class Animal:
    def __init__(self, nombre):
        self.nombre = nombre
    
    def hacer_sonido(self):
        raise NotImplementedError("Debe implementarse en subclase")
    
    def __str__(self):
        return self.nombre

class Gato(Animal):
    def hacer_sonido(self):
        return "Miau!"

class Vaca(Animal):
    def hacer_sonido(self):
        return "Muu!"

gato = Gato("Whiskers")
vaca = Vaca("Lola")
print(gato.hacer_sonido())  # Miau!
print(vaca.hacer_sonido())  # Muu!

# --- Polimorfismo ---
animales = [Gato("Mimi"), Vaca("Clarita"), Gato("Bigotes")]
for animal in animales:
    print(f"{animal}: {animal.hacer_sonido()}")

# --- super() ---
class Vehiculo:
    def __init__(self, marca, modelo):
        self.marca = marca
        self.modelo = modelo
    
    def descripcion(self):
        return f"{self.marca} {self.modelo}"

class Coche(Vehiculo):
    def __init__(self, marca, modelo, puertas):
        super().__init__(marca, modelo)
        self.puertas = puertas
    
    def descripcion(self):
        return f"{super().descripcion()}, {self.puertas} puertas"

coche = Coche("Toyota", "Corolla", 4)
print(coche.descripcion())

# --- Herencia múltiple ---
class A:
    def metodo(self):
        return "A"

class B(A):
    def metodo(self):
        return "B"

class C(A):
    def metodo(self):
        return "C"

class D(B, C):  # MRO: D -> B -> C -> A
    pass

d = D()
print(d.metodo())  # B (sigue MRO)

# --- Métodos especiales (dunder methods) ---
class Punto:
    def __init__(self, x, y):
        self.x = x
        self.y = y
    
    def __str__(self):
        return f"Punto({self.x}, {self.y})"
    
    def __repr__(self):
        return f"Punto({self.x!r}, {self.y!r})"
    
    def __add__(self, otro):
        return Punto(self.x + otro.x, self.y + otro.y)
    
    def __eq__(self, otro):
        return self.x == otro.x and self.y == otro.y
    
    def __lt__(self, otro):
        return (self.x**2 + self.y**2) < (otro.x**2 + otro.y**2)
    
    def __len__(self):
        return int((self.x**2 + self.y**2)**0.5)

p1 = Punto(1, 2)
p2 = Punto(3, 4)
print(p1)              # Punto(1, 2)
print(p1 + p2)         # Punto(4, 6)
print(p1 == Punto(1, 2))  # True
print(p1 < p2)         # True

# --- @classmethod y @staticmethod ---
class UtilMatematica:
    @classmethod
    def desde_string(cls, valor_str):
        """Constructor alternativo."""
        return cls()
    
    @staticmethod
    def es_par(n):
        return n % 2 == 0
    
    @classmethod
    def crear_cero(cls):
        return cls()

print(UtilMatematica.es_par(4))  # True

# --- Dataclasses (Python 3.7+) ---
from dataclasses import dataclass

@dataclass
class Persona:
    nombre: str
    edad: int
    ciudad: str = "Desconocida"
    
    def saludar(self):
        return f"Hola, soy {self.nombre}"

p = Persona("Ana", 25)
print(p)                     # Persona(nombre='Ana', edad=25, ciudad='Desconocida')
print(p.saludar())

if __name__ == "__main__":
    print(f"\n{coche.descripcion()}")
    print(p)
