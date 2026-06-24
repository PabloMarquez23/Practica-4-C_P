import threading
import time

from models.estacion import EstacionAmbiental
from controllers.controlador import ControladorMonitoreo


class EstacionThread(threading.Thread):

    def __init__(
            self,
            estacion,
            controlador,
            lock,
            barrier,
            ciclos):

        super().__init__()

        self.estacion = estacion
        self.controlador = controlador
        self.lock = lock
        self.barrier = barrier
        self.ciclos = ciclos

    def run(self):

        for _ in range(self.ciclos):

            mediciones = self.estacion.generar_mediciones()

            with self.lock:
                self.controlador.agregar_mediciones(
                    mediciones
                )

            self.barrier.wait()


def ejecutar_threading():

    estaciones = [
        EstacionAmbiental("Estacion Centro", "Centro"),
        EstacionAmbiental("Estacion Norte", "Norte"),
        EstacionAmbiental("Estacion Sur", "Sur"),
        EstacionAmbiental("Estacion Este", "Este")
    ]

    controlador = ControladorMonitoreo()

    lock = threading.Lock()

    barrier = threading.Barrier(
        len(estaciones)
    )

    ciclos = 10

    inicio = time.perf_counter()

    hilos = []

    for estacion in estaciones:

        hilo = EstacionThread(
            estacion,
            controlador,
            lock,
            barrier,
            ciclos
        )

        hilos.append(hilo)
        hilo.start()

    for hilo in hilos:
        hilo.join()

    fin = time.perf_counter()

    tiempo = fin - inicio

    return {
        "modo": "Threading",
        "tiempo": tiempo,
        "datos": controlador.obtener_resumen_dict()
    }