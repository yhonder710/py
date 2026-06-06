"""
NIVEL 05 - EXPERT | Ejercicio 03: Patrón Observer
====================================================
Implementa el patrón Observer para un sistema de notificaciones.
  - Sujeto: mantiene lista de observadores y los notifica
  - Observador: recibe y procesa notificaciones
Crea una clase EmailObserver y una clase SMSObserver.
"""

from abc import ABC, abstractmethod

class Observador(ABC):
    @abstractmethod
    def actualizar(self, mensaje: str) -> None:
        pass

class Sujeto:
    def __init__(self):
        pass

    def agregar(self, observador: Observador) -> None:
        pass

    def remover(self, observador: Observador) -> None:
        pass

    def notificar(self, mensaje: str) -> None:
        pass


class EmailObserver(Observador):
    pass

class SMSObserver(Observador):
    pass
