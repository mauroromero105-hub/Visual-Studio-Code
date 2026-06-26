#Nuestro objetivo es hacer una calculadora

#1.Definición y desarrollo --> Creo la función y meto desarrollo de la misma

#Sumar dos numeros
# def calcular_suma

#Las funciones tienen
#1.Entradas --> Son los parametros que la función recibe
#2.Procesos --> Es la tarea que la función hace
#3.Salidas  --> El valor que la función devuelve

#FUNCIONES

#1.Entradas (parametros)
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


def calcular_precio_con_iva(precio_sin_iva:float,porcentaje_iva:float = 21) -> float:
    """Se encarga de calcular un precio con iva incluido

    Args:
        precio_sin_iva (float): El precio sin el iva
        porcentaje_iva (float, optional): El porcenataje del iva. Por defecto 21%.

    Returns:
        float: El precio con iva incluido
    """
    #Si tengo $ 1000 --> $ 210
    monto_iva = precio_sin_iva * (porcentaje_iva) / 100
    precio_final_con_iva = precio_sin_iva + monto_iva
    
    return precio_final_con_iva
    
    

#MAIN
    
#2.Invocación o llamado (MAIN)
# print(sumar(10,5)) 

numero_uno = int(input("Ingrese el numero uno: "))
numero_dos = int(input("Ingrese el numero dos: "))

print(sumar(numero_uno,numero_dos))

# resultado = restar(20,10)
# resultado = restar(numero_dos=20,numero_uno=10)
# print(f"El resultado es: {resultado}")

# Si no le paso el parametro opcional en la llamada es el por defecto
#print(calcular_precio_con_iva(1000))
# Si le paso el parametro opcional va a tomar el que yo le pase
#print(calcular_precio_con_iva(1000,40))