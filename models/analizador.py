from collections import defaultdict
import math


class AnalizadorDatos:

    def analizar(self, mediciones):

        estadisticas = {}

        agrupados = defaultdict(list)

        for m in mediciones:
            agrupados[m.variable].append(m.valor)

        for variable, valores in agrupados.items():

            # Simulación de carga CPU
            carga_cpu = 0

            for valor in valores:

                for _ in range(5000):

                    carga_cpu += math.sqrt(
                        valor * valor
                    )

            estadisticas[variable] = {

                "promedio":
                sum(valores) / len(valores),

                "maximo":
                max(valores),

                "minimo":
                min(valores),

                "cantidad":
                len(valores)
            }

        return estadisticas