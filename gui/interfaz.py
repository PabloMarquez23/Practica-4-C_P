import tkinter as tk
from tkinter import ttk
import platform
import os

from versions.sequential import ejecutar_secuencial
from versions.threading_version import ejecutar_threading
from versions.multiprocessing_version import ejecutar_multiprocessing


class InterfazMonitoreo:

    def __init__(self, root):

        self.root = root

        self.root.title(
            "Sistema de Monitoreo Ambiental - Cuenca"
        )

        self.root.geometry("1000x750")

        self.ts = 0
        self.tt = 0
        self.tp = 0

        titulo = tk.Label(
            root,
            text="Sistema de Monitoreo Ambiental Urbano",
            font=("Arial", 18, "bold")
        )

        titulo.pack(pady=10)

        # CONFIGURACION

        config = tk.Frame(root)
        config.pack(pady=5)

        tk.Label(
            config,
            text="Estaciones:"
        ).grid(row=0, column=0)

        self.combo_estaciones = ttk.Combobox(
            config,
            values=[4, 8, 12],
            width=10
        )

        self.combo_estaciones.current(0)

        self.combo_estaciones.grid(
            row=0,
            column=1,
            padx=5
        )

        tk.Label(
            config,
            text="Ciclos:"
        ).grid(row=0, column=2)

        self.combo_ciclos = ttk.Combobox(
            config,
            values=[10, 20, 30],
            width=10
        )

        self.combo_ciclos.current(0)

        self.combo_ciclos.grid(
            row=0,
            column=3,
            padx=5
        )

        # BOTONES

        botones = tk.Frame(root)

        botones.pack()

        tk.Button(
            botones,
            text="Ejecutar Secuencial",
            width=20,
            command=self.ejecutar_secuencial
        ).grid(row=0, column=0, padx=5)

        tk.Button(
            botones,
            text="Ejecutar Hilos",
            width=20,
            command=self.ejecutar_hilos
        ).grid(row=0, column=1, padx=5)

        tk.Button(
            botones,
            text="Ejecutar Procesos",
            width=20,
            command=self.ejecutar_procesos
        ).grid(row=0, column=2, padx=5)

        self.texto = tk.Text(
            root,
            width=120,
            height=40
        )

        self.texto.pack(pady=10)

        self.mostrar_info_sistema()

    def mostrar_info_sistema(self):

        self.texto.insert(
            tk.END,
            "===== INFORMACION DEL SISTEMA =====\n\n"
        )

        self.texto.insert(
            tk.END,
            f"Python: {platform.python_version()}\n"
        )

        self.texto.insert(
            tk.END,
            f"Sistema Operativo: {platform.system()}\n"
        )

        self.texto.insert(
            tk.END,
            f"Nucleos CPU: {os.cpu_count()}\n"
        )

        self.texto.insert(
            tk.END,
            "GIL: Activo (CPython)\n\n"
        )

    def mostrar_resultados(self, resultado):

        self.texto.delete(1.0, tk.END)

        self.mostrar_info_sistema()

        self.texto.insert(
            tk.END,
            f"Modo: {resultado['modo']}\n"
        )

        self.texto.insert(
            tk.END,
            f"Tiempo: {resultado['tiempo']:.4f} segundos\n\n"
        )

        self.texto.insert(
            tk.END,
            f"Estaciones: {self.combo_estaciones.get()}\n"
        )

        self.texto.insert(
            tk.END,
            f"Ciclos: {self.combo_ciclos.get()}\n\n"
        )

        datos = resultado["datos"]

        self.texto.insert(
            tk.END,
            f"Mediciones: {datos['mediciones']}\n"
        )

        self.texto.insert(
            tk.END,
            f"Alertas: {datos['alertas']}\n"
        )

        self.texto.insert(
            tk.END,
            f"Zona de Riesgo: {datos['zona_riesgo']}\n\n"
        )

        self.texto.insert(
            tk.END,
            "===== ESTACIONES =====\n\n"
        )

        total = int(self.combo_estaciones.get())

        for i in range(total):

            self.texto.insert(
                tk.END,
                f"Estacion {i+1} -> Finalizada\n"
            )

        self.texto.insert(
            tk.END,
            "\n===== ESTADISTICAS =====\n\n"
        )

        for variable, est in datos["estadisticas"].items():

            self.texto.insert(
                tk.END,
                f"{variable}\n"
            )

            self.texto.insert(
                tk.END,
                f" Promedio: {est['promedio']:.2f}\n"
            )

            self.texto.insert(
                tk.END,
                f" Maximo: {est['maximo']:.2f}\n"
            )

            self.texto.insert(
                tk.END,
                f" Minimo: {est['minimo']:.2f}\n\n"
            )

        self.texto.insert(
            tk.END,
            "\n===== METRICAS =====\n\n"
        )

        self.texto.insert(
            tk.END,
            f"Ts = {self.ts:.4f}\n"
        )

        self.texto.insert(
            tk.END,
            f"Tthread = {self.tt:.4f}\n"
        )

        self.texto.insert(
            tk.END,
            f"Tprocess = {self.tp:.4f}\n\n"
        )

        if self.ts > 0 and self.tt > 0:

            self.texto.insert(
                tk.END,
                f"Sthread = {self.ts/self.tt:.2f}\n"
            )

        if self.ts > 0 and self.tp > 0:

            self.texto.insert(
                tk.END,
                f"Sprocess = {self.ts/self.tp:.2f}\n"
            )

    def ejecutar_secuencial(self):

        resultado = ejecutar_secuencial()

        self.ts = resultado["tiempo"]

        self.mostrar_resultados(resultado)

    def ejecutar_hilos(self):

        resultado = ejecutar_threading()

        self.tt = resultado["tiempo"]

        self.mostrar_resultados(resultado)

    def ejecutar_procesos(self):

        resultado = ejecutar_multiprocessing()

        self.tp = resultado["tiempo"]

        self.mostrar_resultados(resultado)


def iniciar_gui():

    root = tk.Tk()

    InterfazMonitoreo(root)

    root.mainloop()