from models.alerta import AlertaAmbiental
from models.analizador import AnalizadorDatos


class ControladorMonitoreo:

    def __init__(self):

        self.mediciones = []
        self.alertas = []

        self.analizador = AnalizadorDatos()

        self.umbrales = {
            "Temperatura": 30,
            "CO2": 900,
            "PM2.5": 70,
            "PM10": 150,
            "Ruido": 100
        }

    def agregar_mediciones(self, nuevas):

        self.mediciones.extend(nuevas)

        for m in nuevas:

            if m.variable in self.umbrales:

                if m.valor > self.umbrales[m.variable]:

                    alerta = AlertaAmbiental(
                        m.estacion,
                        m.zona,
                        m.variable,
                        m.valor,
                        self.umbrales[m.variable]
                    )

                    self.alertas.append(alerta)

    def obtener_estadisticas(self):

        return self.analizador.analizar(
            self.mediciones
        )

    def zona_mayor_riesgo(self):

        riesgos = {}

        for alerta in self.alertas:

            riesgos[alerta.zona] = (
                riesgos.get(alerta.zona, 0) + 1
            )

        if not riesgos:
            return "Sin alertas"

        return max(
            riesgos,
            key=riesgos.get
        )

    def obtener_ultimas_alertas(self, limite=10):

        return [
            str(alerta)
            for alerta in self.alertas[-limite:]
        ]

    def obtener_resumen_dict(
            self,
            tiempo_total=0,
            estaciones=4,
            ciclos=10):

        estadisticas = self.obtener_estadisticas()

        mediciones_por_segundo = 0

        if tiempo_total > 0:

            mediciones_por_segundo = (
                len(self.mediciones)
                / tiempo_total
            )

        return {

            "mediciones":
            len(self.mediciones),

            "alertas":
            len(self.alertas),

            "zona_riesgo":
            self.zona_mayor_riesgo(),

            "estadisticas":
            estadisticas,

            "ultimas_alertas":
            self.obtener_ultimas_alertas(),

            "estaciones":
            estaciones,

            "ciclos":
            ciclos,

            "mediciones_por_segundo":
            round(
                mediciones_por_segundo,
                2
            )
        }

    def resumen(self):

        print("\n========== RESUMEN ==========")

        print(
            f"Mediciones: "
            f"{len(self.mediciones)}"
        )

        print(
            f"Alertas: "
            f"{len(self.alertas)}"
        )

        print(
            f"Zona mayor riesgo: "
            f"{self.zona_mayor_riesgo()}"
        )

        estadisticas = self.obtener_estadisticas()

        for variable, datos in estadisticas.items():

            print(
                f"{variable}: "
                f"Prom={datos['promedio']:.2f} "
                f"Max={datos['maximo']:.2f} "
                f"Min={datos['minimo']:.2f}"
            )

        if self.alertas:

            print("\n===== ALERTAS =====")

            for alerta in self.alertas[:10]:

                print(alerta)