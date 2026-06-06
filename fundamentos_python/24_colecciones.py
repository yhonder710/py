"""
FUNDAMENTO 24: Módulo collections
=================================
Estructuras de datos especializadas: Counter, defaultdict, namedtuple, deque, ChainMap, OrderedDict.
"""

from collections import (
    Counter, defaultdict, namedtuple, deque,
    ChainMap, OrderedDict, UserDict, UserList,
)

# ============================
# C O U N T E R
# ============================

# --- Contar frecuencias ---
colores = ["rojo", "azul", "rojo", "verde", "azul", "rojo"]
contador = Counter(colores)
print(contador)  # Counter({'rojo': 3, 'azul': 2, 'verde': 1})

# Desde string
letras = Counter("abracadabra")
print(letras)  # Counter({'a': 5, 'b': 2, 'r': 2, 'c': 1, 'd': 1})

# Métodos útiles
print(letras.most_common(2))        # [('a', 5), ('b', 2)]
print(letras.most_common())         # todos ordenados
print(letras.total())               # 11 (Python 3.10+)
print(letras["z"])                  # 0 (no KeyError!)

# Operaciones con Counter
c1 = Counter(a=3, b=1)
c2 = Counter(a=1, b=2, c=1)
print(c1 + c2)  # {'a': 4, 'b': 3, 'c': 1}
print(c1 - c2)  # {'a': 2} (solo positivos)
print(c1 & c2)  # {'a': 1, 'b': 1} (intersección, min)
print(c1 | c2)  # {'a': 3, 'b': 2, 'c': 1} (unión, max)

# Elementos como iterador (con repeticiones)
print(list(c1.elements()))  # ['a', 'a', 'a', 'b']

# ============================
# D E F A U L T D I C T
# ============================

# Dict que crea valor por defecto automáticamente
# defaultdict(factory_function)

# --- int como factory (para contar) ---
frec = defaultdict(int)
palabras = ["sol", "luna", "sol", "estrella", "luna", "sol"]
for p in palabras:
    frec[p] += 1  # no KeyError, inicializa en 0
print(dict(frec))  # {'sol': 3, 'luna': 2, 'estrella': 1}

# --- list como factory (agrupar) ---
agrupado = defaultdict(list)
datos = [("fruta", "manzana"), ("fruta", "pera"), ("verdura", "zanahoria")]
for categoria, item in datos:
    agrupado[categoria].append(item)
print(dict(agrupado))  # {'fruta': ['manzana', 'pera'], 'verdura': ['zanahoria']}

# --- set como factory ---
equipos = defaultdict(set)
partidos = [("Real", "Barça"), ("Real", "Atleti"), ("Barça", "Atleti")]
for local, visitante in partidos:
    equipos[local].add(visitante)
    equipos[visitante].add(local)
print(dict(equipos))

# --- lambda como factory ---
default_factory = defaultdict(lambda: "desconocido")
default_factory["nombre"] = "Ana"
print(default_factory["nombre"])      # Ana
print(default_factory["apellido"])    # desconocido

# ============================
# N A M E D T U P L E
# ============================

# Tupla con nombres de campo
Punto = namedtuple("Punto", ["x", "y"])
p = Punto(3, 4)
print(p.x, p.y)       # 3 4
print(p[0], p[1])     # 3 4 (también indexable)
x, y = p              # desempaquetable

# Con defaults
Persona = namedtuple("Persona", ["nombre", "edad", "ciudad"], defaults=["Madrid"])
p1 = Persona("Ana", 25)
p2 = Persona("Luis", 30, "Barcelona")
print(p1)  # Persona(nombre='Ana', edad=25, ciudad='Madrid')

# Métodos extra
diccionario = p1._asdict()  # OrderedDict
print(diccionario)           # {'nombre': 'Ana', 'edad': 25, 'ciudad': 'Madrid'}
p1_mod = p1._replace(edad=26)  # crea nueva instancia modificada
print(p1_mod)  # Persona(nombre='Ana', edad=26, ciudad='Madrid')

# Renombrar campos conflictivos automáticamente
# Campos con *args, **kwargs, etc.
# Ejemplo: Reservado = namedtuple("Reservado", ["class", "def"], rename=True)
# Se renombran a _1, _2

# ============================
# D E Q U E
# ============================

# Cola doblemente terminada (eficiente en ambos extremos)
cola = deque(maxlen=5)  # maxlen opcional

# Añadir
cola.append(1)          # por derecha
cola.appendleft(2)      # por izquierda
cola.extend([3, 4])     # múltiples por derecha
cola.extendleft([0])    # múltiples por izquierda (invierte orden)

# Quitar
print(cola.pop())       # quita y retorna por derecha
print(cola.popleft())   # quita y retorna por izquierda

# Rotación
d = deque([1, 2, 3, 4, 5])
d.rotate(2)    # [4, 5, 1, 2, 3]
d.rotate(-1)   # [5, 1, 2, 3, 4]
print(d)

# Útil para buffer circular (maxlen)
buffer = deque(maxlen=3)
for i in range(10):
    buffer.append(i)
print(buffer)  # deque([7, 8, 9], maxlen=3)

# ============================
# C H A I N M A P
# ============================

# Buscar en múltiples diccionarios como si fueran uno
dict1 = {"a": 1, "b": 2}
dict2 = {"b": 3, "c": 4}
chain = ChainMap(dict1, dict2)
print(chain["a"])  # 1 (de dict1)
print(chain["b"])  # 2 (dict1 tiene prioridad)
print(chain["c"])  # 4 (de dict2)

# Al modificar, solo afecta al primer dict
chain["a"] = 99
print(dict1)  # {'a': 99, 'b': 2}

# Útil para configuraciones (defaults sobreescritos por usuario)
defaults = {"host": "localhost", "port": 8080, "debug": False}
user_config = {"port": 3000}
config = ChainMap(user_config, defaults)
print(config["port"])    # 3000
print(config["debug"])   # False

# ============================
# O R D E R E D D I C T
# ============================

# Dict que mantiene orden de inserción (Python 3.7+ todos los dict lo hacen)
# OrderedDict aún ofrece métodos extra:
od = OrderedDict.fromkeys("abcde", 0)
od.move_to_end("b")          # mueve 'b' al final
od.move_to_end("c", last=False)  # mueve 'c' al inicio
for k, v in od.items():
    print(k, end=" ")  # c a d e b
print()

# popitem(last=True/False) - FIFO o LIFO
od.popitem(last=False)  # elimina primero (FIFO)
od.popitem(last=True)   # elimina ultimo (LIFO)

# ============================
# U S E R D I C T  /  U S E R L I S T
# ============================

# Clases base para crear dict/list personalizados
class MiDict(UserDict):
    def __setitem__(self, key, value):
        print(f"Guardando {key}={value}")
        super().__setitem__(key, value)

d = MiDict()
d["a"] = 1  # "Guardando a=1"

if __name__ == "__main__":
    print(f"\nCounter total: {letras.total()}")
    print(f"Punto: {p}, distancia: {(p.x**2 + p.y**2)**0.5:.2f}")
    print(f"ChainMap port: {config['port']}")
