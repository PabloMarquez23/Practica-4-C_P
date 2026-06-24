import random
from models.medicion import Medicion


class EstacionAmbiental:

    def __init__(self, nombre, zona):

        self.nombre = nombre
        self.zona = zona

        self.estado = "Esperando"

        self.ultima_medicion = None

    def generar_mediciones(self):

        self.estado = "Procesando"

        datos = {
            "Temperatura": random.uniform(10, 35),
            "Humedad": random.uniform(20, 100),
            "CO2": random.uniform(300, 1200),
            "PM2.5": random.uniform(5, 100),
            "PM10": random.uniform(10, 200),
            "Ruido": random.uniform(30, 120)
        }

        mediciones = []

        for variable, valor in datos.items():

            medicion = Medicion(
                self.nombre,
                self.zona,
                variable,
                valor
            )

            self.ultima_medicion = medicion

            mediciones.append(medicion)

        self.estado = "Finalizada"

        return mediciones