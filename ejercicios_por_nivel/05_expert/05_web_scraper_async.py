"""
NIVEL 05 - EXPERT | Ejercicio 05: Web Scraper con Async
===========================================================
Escribe una función asíncrona que reciba una lista de URLs y descargue
el contenido de cada una de forma concurrente usando asyncio + aiohttp.

(Si no tienes aiohttp instalado, simula la descarga con asyncio.sleep)
"""

import asyncio

async def descargar(url: str) -> str:
    pass

async def descargar_todas(urls: list[str]) -> list[str]:
    pass

def main(urls: list[str]) -> list[str]:
    return asyncio.run(descargar_todas(urls))
