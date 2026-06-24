import time

from controllers.controlador import ControladorMonitoreo
from models.estacion import EstacionAmbiental


def ejecutar_secuencial():

    estaciones = [
        EstacionAmbiental("Estacion Centro", "Centro"),
        EstacionAmbiental("Estacion Norte", "Norte"),
        EstacionAmbiental("Estacion Sur", "Sur"),
        EstacionAmbiental("Estacion Este", "Este")
    ]

    controlador = ControladorMonitoreo()

    ciclos = 10

    inicio = time.perf_counter()

    for ciclo in range(ciclos):

        print(f"\nCiclo {ciclo+1}")

        for estacion in estaciones:

            mediciones = estacion.generar_mediciones()

            controlador.agregar_mediciones(mediciones)

    fin = time.perf_counter()

    tiempo = fin - inicio

    return {
        "modo": "Secuencial",
        "tiempo": tiempo,
        "datos": controlador.obtener_resumen_dict()
    }