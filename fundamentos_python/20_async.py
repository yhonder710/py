"""
FUNDAMENTO 20: Programación Asíncrona (async/await)
====================================================
asyncio, corrutinas, tasks, gather, run.
"""

import asyncio
import time

# --- Corrutina básica ---
async def saludar():
    print("Hola...")
    await asyncio.sleep(1)  # simula operacion IO
    print("...Mundo!")
    return "Hecho"

# Ejecutar corrutina
resultado = asyncio.run(saludar())
print(resultado)  # "Hecho"

# --- Múltiples corrutinas secuenciales ---
async def tarea(nombre, duracion):
    print(f"Tarea {nombre} iniciada")
    await asyncio.sleep(duracion)
    print(f"Tarea {nombre} finalizada")
    return f"Resultado {nombre}"

async def secuencial():
    r1 = await tarea("A", 2)
    r2 = await tarea("B", 1)
    return [r1, r2]

# --- Múltiples corrutinas concurrentes (gather) ---
async def concurrente():
    inicio = time.perf_counter()
    
    resultados = await asyncio.gather(
        tarea("A", 2),
        tarea("B", 1),
        tarea("C", 1.5),
    )
    
    fin = time.perf_counter()
    print(f"Tiempo total: {fin - inicio:.2f}s")  # ~2s (no 4.5s)
    return resultados

async def main_concurrente():
    print("=== Concurrente ===")
    res = await concurrente()
    print(f"Resultados: {res}")

# asyncio.run(main_concurrente())

# --- asyncio.gather con excepciones ---
async def tarea_con_error():
    await asyncio.sleep(0.5)
    raise ValueError("Error en tarea")

async def gather_con_error():
    try:
        resultados = await asyncio.gather(
            tarea("A", 1),
            tarea_con_error(),
            return_exceptions=True,  # no propaga, devuelve excepcion
        )
        print(f"Resultados: {resultados}")
        for r in resultados:
            if isinstance(r, Exception):
                print(f"Capturado: {r}")
    except Exception as e:
        print(f"Error no capturado: {e}")

# asyncio.run(gather_con_error())

# --- Tasks ---
async def main_tasks():
    # Crear tasks (se ejecutan en cuanto se crean)
    t1 = asyncio.create_task(tarea("X", 2))
    t2 = asyncio.create_task(tarea("Y", 1))
    
    print("Tasks creadas, haciendo otras cosas...")
    await asyncio.sleep(0.5)
    
    # Esperar resultados
    r1 = await t1
    r2 = await t2
    print(f"Tasks completadas: {r1}, {r2}")

# asyncio.run(main_tasks())

# --- asyncio.wait_for (timeout) ---
async def operacion_lenta():
    await asyncio.sleep(10)
    return "terminado"

async def main_timeout():
    try:
        resultado = await asyncio.wait_for(operacion_lenta(), timeout=2)
        print(resultado)
    except asyncio.TimeoutError:
        print("Timeout: la operacion tardó demasiado")

# asyncio.run(main_timeout())

# --- asyncio.sleep vs time.sleep ---
async def comparar():
    print("Con asyncio.sleep (no bloquea):")
    await asyncio.gather(
        asyncio.sleep(1),
        asyncio.sleep(1),
    )  # 1s total
    
    # time.sleep() bloquearía todo

# --- Async generator ---
async def generador_async():
    for i in range(5):
        await asyncio.sleep(0.1)
        yield i

async def consumir_gen():
    async for valor in generador_async():
        print(f"Async gen: {valor}")

# asyncio.run(consumir_gen())

# --- Async context manager ---
class AsyncRecurso:
    async def __aenter__(self):
        print("Adquiriendo recurso...")
        await asyncio.sleep(0.5)
        return self
    
    async def __aexit__(self, exc_type, exc_val, exc_tb):
        print("Liberando recurso...")
        await asyncio.sleep(0.3)
    
    async def usar(self):
        print("Usando recurso")
        await asyncio.sleep(0.2)

async def main_async_context():
    async with AsyncRecurso() as recurso:
        await recurso.usar()

# asyncio.run(main_async_context())

# --- Semaphore (limitar concurrencia) ---
async def main_semaphore():
    sem = asyncio.Semaphore(2)  # max 2 concurrentes
    
    async def tarea_limitada(id):
        async with sem:
            print(f"Tarea {id} empieza")
            await asyncio.sleep(1)
            print(f"Tarea {id} termina")
    
    await asyncio.gather(*[tarea_limitada(i) for i in range(5)])

# asyncio.run(main_semaphore())

# --- Event Loop ---
async def main_event_loop():
    loop = asyncio.get_running_loop()
    print(f"Loop: {loop}")
    
    # Ejecutar funcion bloqueante en thread pool
    resultado = await loop.run_in_executor(None, time.sleep, 1)
    print("Sleep en thread completado")

# --- Cliente HTTP async con aiohttp ---
# import aiohttp
# async def fetch(url):
#     async with aiohttp.ClientSession() as session:
#         async with session.get(url) as response:
#             return await response.text()

if __name__ == "__main__":
    # Ejecutar demo rápida
    async def demo():
        print("Demo async básico:")
        r = await saludar()
        return r
    
    print(asyncio.run(demo()))
