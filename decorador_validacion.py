# decorador_validacion.py

def validar_numeros(func):
    def envoltura(a, b):
        if not (isinstance(a, (int, float)) and isinstance(b, (int, float))):
            print("❌ Error: Los parámetros deben ser números")
            return
        return func(a, b)
    return envoltura


@validar_numeros
def sumar(a, b):
    return a + b


# Pruebas
print(sumar(5, 7))   # 12
print(sumar("a", 3)) # Error
