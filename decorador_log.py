# decorador_log.py

def log(func):
    def envoltura(*args, **kwargs):
        print(f"📌 Ejecutando función: {func.__name__}")
        return func(*args, **kwargs)
    return envoltura


@log
def saludar():
    print("Hola desde la función saludar")


@log
def despedir():
    print("Adiós desde la función despedir")


# Llamadas de prueba
saludar()
despedir()
