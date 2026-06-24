from versions.sequential import ejecutar_secuencial
from versions.threading_version import ejecutar_threading
from versions.multiprocessing_version import ejecutar_multiprocessing
from gui.interfaz import iniciar_gui

if __name__ == "__main__":
    iniciar_gui()
    print("\n===== VERSION SECUENCIAL =====")
    ts = ejecutar_secuencial()

    print("\n===== VERSION THREADING =====")
    tt = ejecutar_threading()

    print("\n===== VERSION MULTIPROCESSING =====")
    tp = ejecutar_multiprocessing()

    print("\n===== COMPARACION =====")

    print(f"Ts       = {ts:.4f}")
    print(f"Tthread  = {tt:.4f}")
    print(f"Tprocess = {tp:.4f}")

    if tt > 0:
        print(f"Sthread = {ts/tt:.2f}")

    if tp > 0:
        print(f"Sprocess = {ts/tp:.2f}")