"""
NIVEL 03 - INTERMEDIO | Ejercicio 01: Fusión de Diccionarios
===============================================================
Escribe una función que reciba dos diccionarios y los fusione.
Si hay claves repetidas, el segundo diccionario sobrescribe al primero.
"""

def fusionar_dicts(d1: dict, d2: dict) -> dict:
    keys_similares = []
    for i in d1.keys():
        for j in d2.keys():
            if i == j:
                keys_similares.append(j)


    for keys in keys_similares:
        d1[keys] = d2[keys]

    merge = d1 | d2

    return merge


player_1 = {
    "name": "Kpo710",
    "main": "graves"
}

player_2 = {
    "ping": 42,
    "id": 2006,
    "main": "zed",
    "name": "ErickMaster"
}


fusionar_dicts(player_1, player_2)
