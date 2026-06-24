class AlertaAmbiental:

    def __init__(self, estacion, zona, variable, valor, umbral):
        self.estacion = estacion
        self.zona = zona
        self.variable = variable
        self.valor = valor
        self.umbral = umbral

    def __str__(self):
        return (f"ALERTA -> {self.zona} | {self.variable} "
                f"Valor={self.valor:.2f} Umbral={self.umbral}")