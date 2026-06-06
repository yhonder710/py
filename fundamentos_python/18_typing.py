"""
FUNDAMENTO 18: Type Hints (Tipado Estático)
===========================================
Anotaciones de tipo, typing module, Protocol, Generic.

Python 3.5+ - chequeo con mypy, pyright, etc.
"""

from typing import (
    List, Dict, Tuple, Set, Optional, Union, Any,
    TypeVar, Generic, Callable, Iterable, Iterator,
    Protocol, Literal, Final, TypeAlias, NewType,
    overload, cast, NoReturn
)

# --- Tipos básicos ---
nombre: str = "Ana"
edad: int = 25
altura: float = 1.68
activo: bool = True

# --- Colecciones (formato antiguo < 3.9) ---
nombres: List[str] = ["Ana", "Luis"]
edades: Dict[str, int] = {"Ana": 25, "Luis": 30}
punto: Tuple[int, int, int] = (1, 2, 3)
etiquetas: Set[str] = {"py", "js"}

# --- Colecciones (Python 3.9+, nativo) ---
nombres_nuevo: list[str] = ["Ana", "Luis"]
edades_nuevo: dict[str, int] = {"Ana": 25}
tupla_nuevo: tuple[int, ...] = (1, 2, 3, 4)
set_nuevo: set[str] = {"a", "b"}

# --- Optional ---
# Equivale a Union[T, None]
resultado: Optional[str] = None
resultado = "ok"

# --- Union ---
def procesar(valor: Union[int, str]) -> str:
    return str(valor)

# Python 3.10+:
# def procesar(valor: int | str) -> str:
#     return str(valor)

# --- Any (desactivar chequeo) ---
valor_generico: Any = 42
valor_generico = "texto"  # ok, no hay chequeo

# --- TypeVar (genéricos) ---
T = TypeVar("T")

def primer_elemento(lista: list[T]) -> T:
    return lista[0]

print(primer_elemento([1, 2, 3]))    # int
print(primer_elemento(["a", "b"]))   # str

# --- Generic (clases genéricas) ---
class Caja(Generic[T]):
    def __init__(self, contenido: T):
        self.contenido = contenido
    
    def obtener(self) -> T:
        return self.contenido
    
    def cambiar(self, nuevo: T) -> None:
        self.contenido = nuevo

caja_str: Caja[str] = Caja("hola")
caja_int: Caja[int] = Caja(42)
print(caja_str.obtener())  # hola
print(caja_int.obtener())  # 42

# --- TypeVar con restricciones ---
Num = TypeVar("Num", int, float)  # solo int o float

def sumar(a: Num, b: Num) -> Num:
    return a + b

# --- Callable ---
def ejecutar(funcion: Callable[[int, int], int], a: int, b: int) -> int:
    return funcion(a, b)

print(ejecutar(lambda x, y: x + y, 3, 4))  # 7

# --- Protocol (duck typing estático) ---
class Volable(Protocol):
    def volar(self) -> str: ...

class Pajaro:
    def volar(self) -> str:
        return "Volando con alas"

class Avion:
    def volar(self) -> str:
        return "Volando con motores"
    
    def aterrizar(self) -> str:
        return "Aterrizando"

def hacer_volar(objeto: Volable) -> None:
    print(objeto.volar())

hacer_volar(Pajaro())  # Ok
hacer_volar(Avion())   # Ok (tiene volar())

# --- Literal (valores específicos) ---
def set_modo(modo: Literal["auto", "manual", "debug"]) -> None:
    print(f"Modo: {modo}")

set_modo("auto")
# set_modo("otro")  # Error de tipo

# --- Final (constante) ---
PI: Final[float] = 3.1416
# PI = 3.0  # Error (no reasignable)

# --- TypeAlias ---
Vector: TypeAlias = list[float]
Matriz: TypeAlias = list[list[float]]

def escalar(v: Vector, factor: float) -> Vector:
    return [x * factor for x in v]

# --- NewType ---
UserId = NewType("UserId", int)

def get_user_name(id: UserId) -> str:
    return f"Usuario {id}"

user_id = UserId(42)
print(get_user_name(user_id))  # Usuario 42
# get_user_name(42)  # Error de tipo (no es UserId)

# --- overload ---
@overload
def duplicar(valor: int) -> int: ...

@overload
def duplicar(valor: str) -> str: ...

def duplicar(valor: int | str) -> int | str:
    if isinstance(valor, int):
        return valor * 2
    return valor + valor

print(duplicar(5))      # 10 (int)
print(duplicar("ok"))   # "okok" (str)

# --- cast (forzar tipo) ---
x: object = "texto"
# y: str = x  # Error de tipo
y: str = cast(str, x)  # forzamos el tipo

# --- NoReturn (funcion que nunca retorna) ---
def error_irrecuperable() -> NoReturn:
    raise RuntimeError("Error fatal")

# --- Iterable / Iterator ---
def duplicar_numeros(nums: Iterable[int]) -> Iterator[int]:
    for n in nums:
        yield n * 2

# --- Self (Python 3.11+) ---
# from typing import Self
# 
# class MiClase:
#     def clone(self) -> Self:
#         return self.__class__()

if __name__ == "__main__":
    print(f"\nCaja: {caja_str.obtener()}")
