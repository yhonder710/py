"""
EJERCICIO CON PATRÓN - DÍA 01: Strategy
=========================================
ENUNCIADO:
Una tienda en línea necesita calcular descuentos según el tipo de cliente.
Actualmente tiene 3 tipos de cliente, pero pueden aparecer más en el futuro.

Tipos de cliente y sus descuentos:
    - Normal: sin descuento (0%)
    - Premium: 20% de descuento
    - VIP: 40% de descuento

APLICA EL PATRÓN STRATEGY:
    - Define una interfaz/common para las estrategias de descuento.
    - Implementa una estrategia concreta para cada tipo de client.
    - Crea una clase `CalculadoraDescuento` que reciba la estrategia y calcule
    el precio final dado un monto original.

NO uses if/elif/else. El patrón Strategy debe hacer el código extensible
sin modificar la lógica existente.


Completa el código:
"""
from abc import ABC, abstractmethod


class EstrategiaDescuento(ABC):
    @abstractmethod
    def aplicar(self, monto: float) -> float:
        pass


# --- Tus estrategias aquí ---


class CalculadoraDescuento:
    def __init__(self, estrategia: EstrategiaDescuento):
        self._estrategia = estrategia

    def calcular(self, monto: float) -> float:
        return self._estrategia.aplicar(monto)

    def cambiar_estrategia(self, estrategia: EstrategiaDescuento) -> None:
        self._estrategia = estrategia

