def get_int(mensaje:str, mensaje_error:str, minimo:int, maximo:int, reintentos:int) -> int|None:
    print(mensaje)
    intentos = 0
    datos = int(input("Ingresar número: "))
    while datos < minimo or datos > maximo:
        intentos += 1
        print(mensaje_error)
        if intentos == reintentos:
            print("Se ha quedado sin intentos")
            break
        datos = int(input("Reingrese el número: "))

    if intentos < reintentos:
        print(f"El número escrito es: {datos}\n¡Dato válidado!")      
    
    return datos

# Realizar una función recursiva que calcule la suma de los primeros números naturales

def sumar_naturales(numero: int) -> int:
    if numero == 1:
        resultado = 1
    else:
        resultado = numero + sumar_naturales(numero - 1)
    
    return resultado

# numero = get_int("Ingresar un número natural", "Error, número incorrecto", 1, 100000000, 10)
# print(f"El resultado es: {sumar_naturales(numero)}")

# Realizar una función recursiva que calcule la potencia de un número:

def calcular_potencia(base: int, exponente:int) -> float:
    if exponente == 0:
        resultado = 1
    elif exponente < 0:
        resultado = 1 / calcular_potencia(base, -exponente)
    elif exponente % 2 == 0:
        resultado = calcular_potencia(base * base, exponente // 2)
    else:
        resultado = base * calcular_potencia(base * base, (exponente - 1) // 2)
    
    return resultado

# base = get_int("Ingresar base", "Error, número incorrecto", -1000, 1000, 10)
# exponente = get_int("Ingresar exponente", "Error, número incorrecto", -1000, 1000, 10)
# print(f"El resultado de la potenciación es: {calcular_potencia(base, exponente):.2f}")

# Realizar una función recursiva que permita realizar la suma de los dígitos de un número:



# Realizar una función para calcular el número de Fibonacci de un número ingresado por consola. La función deberá seguir el siguiente prototipo:

