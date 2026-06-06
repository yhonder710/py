"""
NIVEL 05 - EXPERT | Ejercicio 04: Serialización Personalizada
===============================================================
Implementa una clase `Config` que:
  - Se pueda guardar a disco en formato JSON
  - Se pueda cargar desde disco
  - Use @property para validar tipos
  - Maneje valores por defecto

Métodos:
  - save(ruta: str)
  - load(ruta: str) -> Config (classmethod)
"""

import json

class Config:
    def __init__(self, host: str = "localhost", port: int = 8080, debug: bool = False):
        pass

    @property
    def host(self) -> str:
        pass

    @host.setter
    def host(self, valor: str) -> None:
        pass

    @property
    def port(self) -> int:
        pass

    @port.setter
    def port(self, valor: int) -> None:
        pass

    def save(self, ruta: str) -> None:
        pass

    @classmethod
    def load(cls, ruta: str) -> "Config":
        pass
