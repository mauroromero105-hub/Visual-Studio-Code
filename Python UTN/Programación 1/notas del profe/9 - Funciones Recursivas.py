#Una función recursiva es una función que se llama a si misma para resolver un problema

#No tienen un caso base (equivalente a un bucle infinito)
# def funcion_recursiva(contador:int):
#     print(contador)
#     contador += 1
#     funcion_recursiva(contador)

# def contar_numeros(contador:int,maximo:int) -> None:
#     if contador <= maximo:
#         print(contador)
#         contador += 1
#         print(contar_numeros(contador,maximo))
#     else:
#         #CASO BASE
#         print("TERMINO LA RECURSIVIDAD")

def calcular_factorial(numero:int) -> int | str:
    """Se encarga de calcular el factorial de un número.

    Args:
        numero (int): El número al que le debo calcular el factorial

    Returns:
        int | str: El resultado de ese factorial o en caso de un número negativo, un mensaje error.
    """
    if numero == 0 or numero == 1:
        #CASO BASE
        #No hay recursividad
        resultado = 1
    else:
        if numero > 0:
            # n! = n * (n - 1)!
            resultado = numero * calcular_factorial(numero - 1)
        else:
            resultado = "ERROR"
        
    return resultado
    
# contador = 0

# while True:
#     print(contador)
#     contador += 1

#funcion_recursiva(1)
# print(contar_numeros(1,3))

# print(calcular_factorial(0))
# print(calcular_factorial(1))
# print(calcular_factorial(2))
# print(calcular_factorial(3))
# print(calcular_factorial(4))
# print(calcular_factorial(5))

# factorial = calcular_factorial(20)
# print(f"20! = {factorial}")


# def sumatorio(num):
#     if num < 0:
#         print("Error")
#     elif num == 0:
#         return 0
#     else:
#         return num + sumatorio(num - 1)


numero = int(input("Ingresar numero: "))
print(f"Sumatorio: {calcular_factorial(numero)}")