import multiprocessing
import time

from models.estacion import EstacionAmbiental
from controllers.controlador import ControladorMonitoreo


def proceso_estacion(estacion, queue, ciclos):

    for _ in range(ciclos):

        mediciones = estacion.generar_mediciones()

        queue.put(mediciones)


def ejecutar_multiprocessing():

    estaciones = [
        EstacionAmbiental("Estacion Centro", "Centro"),
        EstacionAmbiental("Estacion Norte", "Norte"),
        EstacionAmbiental("Estacion Sur", "Sur"),
        EstacionAmbiental("Estacion Este", "Este")
    ]

    controlador = ControladorMonitoreo()

    ciclos = 10

    queue = multiprocessing.Queue()

    procesos = []

    inicio = time.perf_counter()

    for estacion in estaciones:

        p = multiprocessing.Process(
            target=proceso_estacion,
            args=(estacion, queue, ciclos)
        )

        procesos.append(p)
        p.start()

    total_paquetes = len(estaciones) * ciclos

    for _ in range(total_paquetes):

        mediciones = queue.get()

        controlador.agregar_mediciones(
            mediciones
        )

    for p in procesos:
        p.join()

    fin = time.perf_counter()

    tiempo = fin - inicio

    return {
        "modo": "Multiprocessing",
        "tiempo": tiempo,
        "datos": controlador.obtener_resumen_dict()
    }