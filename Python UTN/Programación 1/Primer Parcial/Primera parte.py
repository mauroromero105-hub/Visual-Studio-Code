#------------------------------------------------------------------------------------------
# 1. Carga aleatoria de un array de flotantes [30 %]
# Enunciado:
# Crear un algoritmo que realice la carga aleatoria de un arreglo unidimensional de
# números reales (flotantes). El tamaño del arreglo debe ser de 10 elementos.
# Requisitos:
# ● Mostrar el arreglo completo una vez cargado.
# ● Validar que realmente se ingresen números, si se ingresan letras o cualquier otra cosa
# pedir un reingreso de datos.
# ● Explicar brevemente cómo funciona el algoritmo: ¿qué hace cada parte?, ¿cómo funciona
# la carga aleatoria?

array_flotante = [None] * 10
print(f"Array sin carga: {array_flotante}")

respuesta = "si"
while respuesta == "si" or respuesta == "Si":
    entrada_valida = False
    while not entrada_valida:
        numero = input("Ingrese un número real (flotante): ")
        punto = 0
        es_valido = True
        for i in range(len(numero)):
            if numero[i] == '.':
                punto += 1
                if punto > 1:
                    es_valido = False
                    break
            elif numero[i] < '0' or numero[i] > '9':
                es_valido = False
                break
        if es_valido and len(numero) > 0:
            parte_entera = 0
            parte_decimal = 0
            divisor = 1
            punto_encontrado = False
            for ch in numero:
                if ch == '.':
                    punto_encontrado = True
                else:
                    digito = ord(ch) - ord('0')
                    if not punto_encontrado:
                        parte_entera = parte_entera * 10 + digito
                    else:
                        parte_decimal = parte_decimal * 10 + digito
                        divisor *= 10
            numero_flotante = parte_entera + (parte_decimal / divisor)
            entrada_valida = True
        else:
            print("Error: Ingrese un número válido.")
    indice_valido = False
    while not indice_valido:
        indice = input("Ingrese el índice donde guardar el dato (0 a 9): ")
        es_digito = True
        for ch in indice:
            if ch < '0' or ch > '9':
                es_digito = False
                break
        if es_digito:
            indice = int(indice)
            if 0 <= indice < len(array_flotante):
                indice_valido = True
            else:
                print("Error: índice fuera del rango permitido (0-9).")
        else:
            print("Error: ingrese solo números enteros para el índice.")
    array_flotante[indice] = numero_flotante
    respuesta = input("¿Desea continuar cargando datos? (Si/No): ")

# print("\n--- RESULTADOS ---")
# for i in range(len(array_flotante)):
#     print(f"Índice {i}: {array_flotante[i]}")
# print(f"\nArray final: {array_flotante}")

#------------------------------------------------------------------------------------------
#2. Recursividad – Elegir UNA opción [30 %]
#Enunciado:
#Implementar una de las siguientes funciones de manera recursiva:
#a) Factorial
#b) Fibonacci
#c) Potencia (base elevada al exponente)
#Explicar el funcionamiento de la misma y además:
#● Explicar cuál es el caso base de la recursión elegida.
#● Responder:
#¿Es realmente eficiente el uso de recursividad para resolver este problema? ¿Por qué sí o por qué no?

def calcular_factorial(numero:int) -> int | str:
    """Se encarga de calcular el factorial de un número.

    Args:
        numero (int): El número al que le debo calcular el factorial

    Returns:
        int | str: El resultado de ese factorial o en caso de un número negativo, un mensaje error.
    """
    if numero == 0 or numero == 1:
        resultado = 1
    else:
        if numero > 0:
            resultado = numero * calcular_factorial(numero - 1)
        else:
            resultado = "ERROR"
        
    return resultado

# numero = int(input("Ingresar numero: "))
# print(f"Factorial: {calcular_factorial(numero)}")

#------------------------------------------------------------------------------------------
# 3. Cadenas – Vocales duplicadas [40 %]
# Enunciado:
# Crear una función que reciba una cadena de caracteres y retorne una nueva cadena,eliminando las vocales repetidas, conservando solo la primera aparición de cada una. El resultado debe mantener el orden original de los caracteres.
# 🔸 Condiciones:
# ● Las vocales se consideran iguales sin importar si están en mayúsculas o minúsculas.
# Ejemplo: 'A' y 'a' cuentan como la misma vocal.
# ● Solo se eliminan las vocales repetidas. Las consonantes siempre se mantienen.
# ● Sólo debe utilizarse:
# ○ ord() y chr() para trabajar con caracteres.
# ○ Algoritmia básica vista en clase (estructuras de control como if, for, variables
# auxiliares, moverse entre posiciones, etc.).
# ○ No deben usarse métodos de cadenas como lower(), find(), count(), etc.
# 🔸 Ejemplo:
# ● Entrada: mariano
# ● Salida: marino
# 🔸 Además deben explicar:
# ● ¿Cómo identificaron si un carácter era una vocal?
# ● ¿Cómo evitaron agregar vocales repetidas?
# ● ¿Qué estrategia usaron para preservar el orden de la cadena?
# ● ¿Por qué debo retornar una nueva cadena y no puedo modificar la original?

def elimina_vocales_repetidas(cadena:str) -> str:
    cadena_copia = ""
    contador_vocales = [0,0,0,0,0]
    
    for i in range(len(cadena)):
        auxiliar = cadena[i]
        codigo = ord(auxiliar)

        if codigo >= 65 and codigo <= 90:
            codigo = codigo + 32
        letra = chr(codigo)

        if letra == 'a': indice = 0
        elif letra == 'e': indice = 1
        elif letra == 'i': indice = 2
        elif letra == 'o': indice = 3
        elif letra == 'u': indice = 4
        else: indice = -1

        if indice == -1 or contador_vocales[indice] == 0:
            cadena_copia = cadena_copia + auxiliar
            if indice != -1:
                contador_vocales[indice] = 1
        
    return cadena_copia

# texto = input("Ingrese la cadena: ")
# print(elimina_vocales_repetidas(texto))