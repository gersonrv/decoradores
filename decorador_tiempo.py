# decorador_tiempo.py
import time

def medir_tiempo(func):
    def envoltura(*args, **kwargs):
        inicio = time.time()
        resultado = func(*args, **kwargs)
        fin = time.time()
        print(f"⏱ Tiempo de ejecución: {fin - inicio:.4f} segundos")
        return resultado
    return envoltura


@medir_tiempo
def proceso_lento():
    print("Ejecutando proceso...")
    time.sleep(2)
    print("Proceso finalizado")


# Ejecución de prueba
proceso_lento()
