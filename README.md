# Sistema de Monitoreo Ambiental Urbano

## Descripción

Este proyecto implementa un sistema de monitoreo ambiental urbano para la ciudad de Cuenca utilizando programación concurrente en Python.

El sistema simula estaciones ambientales encargadas de generar mediciones de:

- Temperatura
- Humedad
- CO2
- PM2.5
- PM10
- Ruido

Posteriormente se analizan los datos generados, se detectan alertas ambientales y se calculan estadísticas generales.

Se implementaron tres versiones:

1. Secuencial
2. Basada en Hilos (Threading)
3. Basada en Procesos (Multiprocessing)

---

# Requisitos

- Python 3.13 o superior
- Tkinter

Verificar versión:

```bash
python --version
```

---

# Estructura del Proyecto

```text
proyectos_hilos_procesos/

├── controllers/
│   └── controlador.py
│
├── models/
│   ├── alerta.py
│   ├── analizador.py
│   ├── estacion.py
│   └── medicion.py
│
├── versions/
│   ├── sequential.py
│   ├── threading_version.py
│   └── multiprocessing_version.py
│
├── gui/
│   └── interfaz.py
│
├── main.py
└── README.md
```

---

# Instalación

Clonar o descargar el proyecto.

Ingresar a la carpeta:

```bash
cd proyectos_hilos_procesos
```

No se requieren librerías externas ya que únicamente se utilizan módulos estándar de Python:

- threading
- multiprocessing
- tkinter
- time
- random
- math
- platform
- os

---

# Ejecución

Desde la carpeta principal ejecutar:

```bash
python main.py
```

Se abrirá la interfaz gráfica.

---

# Funcionalidades

La aplicación permite:

- Seleccionar número de estaciones ambientales.
- Seleccionar cantidad de ciclos de simulación.
- Ejecutar la versión secuencial.
- Ejecutar la versión basada en hilos.
- Ejecutar la versión basada en procesos.
- Mostrar estadísticas ambientales.
- Mostrar alertas detectadas.
- Mostrar métricas de rendimiento.
- Mostrar información del entorno de ejecución.

---

# Información del Entorno

Durante las pruebas se utilizó:

| Parámetro | Valor |
|------------|---------|
| Python | 3.13.14 |
| Sistema Operativo | Windows |
| Núcleos CPU | 8 |
| GIL | Activo (CPython) |

---

# Capturas de Pantalla

## Interfaz Principal

![Interfaz Principal](capturas/interfaz_principal.png)

---

## Ejecución Secuencial

![Secuencial](capturas/secuencial.png)

---

## Ejecución con Hilos

![Threading](capturas/threading.png)

---

## Ejecución con Procesos

![Multiprocessing](capturas/multiprocessing.png)

---

# Tabla Comparativa de Resultados

| Métrica | Secuencial | Threading | Multiprocessing |
|----------|-----------|-----------|----------------|
| Estaciones | 4 | 4 | 4 |
| Ciclos | 10 | 10 | 10 |
| Mediciones | 240 | 240 | 240 |
| Alertas | 57 | 63 | 60 |
| Tiempo (s) | 0.0045 | 0.0044 | 0.2133 |
| Speedup | 1.00 | 1.02 | 0.02 |

---

# Fórmulas Utilizadas

## Aceleramiento con Hilos

Sthread = Ts / Tthread

Sthread = 0.0045 / 0.0044

Sthread = 1.02

---

## Aceleramiento con Procesos

Sprocess = Ts / Tprocess

Sprocess = 0.0045 / 0.2133

Sprocess = 0.02

---

# Conclusiones

- Se implementó correctamente la simulación ambiental utilizando programación concurrente.
- Los hilos presentaron un rendimiento similar a la versión secuencial.
- Los procesos mostraron una sobrecarga mayor para cargas pequeñas.
- La interfaz gráfica permite visualizar los resultados de manera sencilla.
- Se verificó el funcionamiento de mecanismos de sincronización y comunicación entre tareas concurrentes.

---
