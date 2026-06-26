#Realizar una calculadora

#FUNCIONES

def sumar(numero_uno:int,numero_dos:int) -> int:
    """Se encarga de sumar dos numeros enteros.

    Args:
        numero_uno (int): El primer numero
        numero_dos (int): El segundo numero

    Returns:
        int: El resultado de la suma
    """
    #2.Procesos (la operacion que la función hace)
    resultado = numero_uno + numero_dos
    #3.Salida (el resultado)
    return resultado

def restar(numero_uno:int,numero_dos:int) -> int:
    """Se encarga de restar dos numeros enteros.

    Args:
        numero_uno (int): El primer numero
        numero_dos (int): El segundo numero

    Returns:
        int: El resultado de la resta
    """
    resultado = numero_uno - numero_dos
    return resultado

def multiplicar(numero_uno:int,numero_dos:int) -> int:
    """Se encarga de multiplicar dos numeros enteros.

    Args:
        numero_uno (int): El primer numero
        numero_dos (int): El segundo numero

    Returns:
        int: El resultado de la multiplicación
    """
    resultado = numero_uno * numero_dos
    return resultado

def dividir(numero_uno:int,numero_dos:int) -> float | str:
    """Se encarga de dividir dos numeros

    Args:
        numero_uno (int): El primer numero
        numero_dos (int): El segundo numero

    Returns:
        float | str: Devuelve el resultado de la división en caso de dividir por cero devuelve un mensaje de error
    """
    if numero_dos != 0:
        resultado = numero_uno / numero_dos
    else:
        resultado = "NO ES UN NUMERO"

    return resultado

#Crear una función que le solicite al usuario el ingreso de un número entero y lo retorne.

def ingresar_entero(mensaje:str) -> int:
    numero = int(input(mensaje))
    return numero
#MAIN

numero_uno = ingresar_entero("Ingrese el primer numero: ")
numero_dos = ingresar_entero("Ingrese el segundo numero: ")

resultado_suma = sumar(numero_uno,numero_dos)
resultado_resta = restar(numero_uno,numero_dos)
resultado_division = dividir(numero_uno,numero_dos)
resultado_multiplicacion = multiplicar(numero_uno,numero_dos)

print(f"La suma es: {resultado_suma}\nLa resta es: {resultado_resta}\nLa division es: {resultado_division}\nLa multiplicacion es: {resultado_multiplicacion}")