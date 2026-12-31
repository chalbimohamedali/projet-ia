import asyncio
import time 


async def tache(numero: int) -> str:
    print(f"Debut de la tache {numero}")
    await asyncio.sleep(2)
    print(f"Fin de la tache {numero}")
    return f"resultat {numero}"

async def sequentiel () ->None:
    for numero in range(1, 6):
        await tache(numero)

async def parallele() ->None:
    resultats = await asyncio.gather(tache(1), tache(2), tache(3), tache(4), tache(5))
    print(resultats)

debut = time.perf_counter()
asyncio.run(sequentiel())
print(f"Sequentiel : {time.perf_counter() - debut:.1f} secondes")

debut = time.perf_counter()
asyncio.run(parallele())
print(f"Parallele : {time.perf_counter() - debut:.1f} secondes")