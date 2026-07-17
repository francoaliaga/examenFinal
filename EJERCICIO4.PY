import asyncio
from datetime import datetime

async def ejecutar_tarea(nombre, segundos):
    print(f"\nTarea: {nombre}")
    print(f"Inicio: {datetime.now().strftime('%H:%M:%S')}")
    print(f"Duración: {segundos} segundos")

    await asyncio.sleep(segundos)

    print(f"Fin de {nombre}: {datetime.now().strftime('%H:%M:%S')}")

async def main():
    tarea1 = asyncio.create_task(ejecutar_tarea("Descarga", 5))
    tarea2 = asyncio.create_task(ejecutar_tarea("Respaldo", 3))
    tarea3 = asyncio.create_task(ejecutar_tarea("Actualización", 7))

    await asyncio.gather(tarea1, tarea2, tarea3)

    print("\nTodas las tareas han finalizado.")

asyncio.run(main())