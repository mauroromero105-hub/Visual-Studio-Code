# Crear una función que le solicite al usuario el ingreso de un número entero y lo retorne.

def ingresar_entero(numero:int) -> int:
    """Se encarga de pedir un numero entero

    Args:
        numero (int): Mensaje para facilitar el ingreso de número

    Returns:
        int: el numero entero
    """
    numero = int(input(numero))
    return numero

numero_uno = ingresar_entero("Ingrese un numero: ")
print(f"El número ingresado es: {numero_uno}")

# Crear una función que le solicite al usuario el ingreso de un número flotante y lo retorne.

def ingresar_flotante(numero:float) -> float:
    """Se pide un numero flotante

    Args:
        numero (float): Facilita el pedido de numero flotante

    Returns:
        float: El numero flotante
    """
    numero = float(input(numero))
    return numero

numero_flotante = ingresar_flotante("Ingrese un numero: ")
print(f"El numero ingresado es: {numero_flotante}")

# Crear una función que le solicite al usuario el ingreso de una cadena y la retorne. 

def ingrensar_cadena(mensaje:str):
    """Se pide el ingreso de una cadena

    Args:
        mensaje (str): Facilita el pedido de mensaje

    Returns:
        str: La cadena
    """
    cadena = str(input(mensaje))
    return cadena

mensaje_cadena = ingrensar_cadena("Ingrese un mensaje de texto: ")
print(f"La cadena ingresada es: {mensaje_cadena}")

# Escribir una función que calcule el área de un rectángulo. La función recibe la base y la altura y retorna el área. 

def calcular_area_rec(num_1:int, num_2:int,) ->int:
    """Se pide el ingreso de la base y la altura para sacar el resultado

    Args:
        num_1 (int): El numero de la base
        num_2 (int): EL numero de la altura

    Returns:
        int: El numero del area
    """
    resultado = num_1 * num_2
    return resultado

resultado = calcular_area_rec()
print(resultado)

# Escribe una función que calcule el área de un círculo. La función debe recibir el radio como parámetro y devolver el área.

def calcular_area_cir(radio:int) -> float:
    """Se pide el radio del circulo

    Args:
        radio (int): El radio

    Returns:
        float: El area del circulo
    """
    area = 3.14159 * (radio ** 2)
    return area

area = calcular_area_cir()
print(f"EL área del circulo es: {area}")

# Crea una función que verifique si un número dado es par o impar. La función debe imprimir un mensaje indicando si el número es par o impar.

def verificar_par(num1:int) -> str:
    """Verificador de par o impar

    Args:
        num1 (int): El numero ingresado a verificar

    Returns:
        str: El mensaje de esa verificacion
    """
    verificado = num1 % 2
    if verificado == 0:
        print(f"El numero {num1} es par")
    else:
        print(f"El numero {num1} es impar")
    
    return num1

mensaje = verificar_par()

# Crea una función que verifique si un número dado es par o impar. La función retorna True si el número es par, False en caso contrario.

def verificar_par(num1:int):
    """Verifica si es par o impar

    Args:
        num1 (int): Numero a verificar

    Returns:
        bool: True o False
    """
    return num1 % 2 == 0

numero = int(input("Ingresar numero: "))
if verificar_par(numero):
    print(f"El número {numero} es par")
else:
    print(f"El número {numero} es impar")

# Define una función que encuentre el máximo de tres números. La función debe aceptar tres argumentos y devolver el número más grande.

def buscar_maximo(num1:int, num2:int, num3:int) -> int:
    """Encuentra el número maximo

    Args:
        num1 (int): Un número
        num2 (int): Otro número
        num3 (int): Ultimo número

    Returns:
        Int: El número maximo
    """
    return max(num1, num2, num3)

numero_1 = int(input("Ingresar un número: "))
numero_2 = int(input("Ingresar otro número: "))
numero_3 = int(input("Ingresar ultimo número: "))
numero_maximo = buscar_maximo(numero_1, numero_2, numero_3)
print(f"EL numero maximo es: {numero_maximo}")


# Diseña una función que calcule la potencia de un número. La función debe recibir la base y el exponente como argumentos y devolver el resultado.

def calcular_potencia(base:int, exponente:int) ->int:
    """Calcula la potencia

    Args:
        base (int): El número base
        exponente (int): El exponente a usar

    Returns:
        int: resultado de la potenciación
    """
    potencia = base ** exponente
    return potencia

numero = int(input("Ingresar la base: "))
potenciador = int(input("Ingresar el exponente: "))
resultado = calcular_potencia(numero, potenciador)
print(f"El resultado es: {resultado}")


# Crear una función que reciba un número y retorne True si el número es primo, False en caso contrario.

def buscar_primo(num1:int) -> bool:
    """Te dice si el número es primo o no

    Args:
        num1 (int): Número a examinar

    Returns:
        bool: Te dice true si es primo o false si no lo es
    """
    if num1 < 2:
        return False
    for i in range(2, int(num1 ** 0.5) + 1):
        if num1 % i == 0:
            return False
    
    return True

numero = int(input("Ingresar un número: "))
if buscar_primo(numero):
    print(f"El número {numero} es primo")
else:
    print(f"EL número {numero} no es primo")

# Crear una función que (utilizando el algoritmo del ejercicio de la guia de for), muestre todos los números primos comprendidos entre entre la unidad y un número ingresado como parámetro. La función retorna la cantidad de números primos encontrados. Modularizar todo lo posible.

def buscar_primo(num1:int) -> bool:
    """Busca números primos entre 1 y el número dado

    Args:
        num1 (int): Es el parametro final para buscar

    Returns:
        int: En lista los números primos
    """
    print(f"Los numeros primos entre 1 y {num1} son:")
    cant_primo = 0

    for i in range(2, num1 + 1):
        contador = 0
        for j in range(1, i + 1):
            if i % j == 0:
                contador += 1
        if contador == 2:
            cant_primo += 1
            print(i)
    print(f"La cantidad de números primos que hay son: {cant_primo}")
    return i

numero = int(input("Ingresar un número: "))
resultado = buscar_primo(numero)


# Crear una función que imprima la tabla de multiplicar de un número recibido como parámetro. La función debe aceptar parámetros opcionales (inicio y fin) para definir el rango de multiplicación. Por defecto es del 1 al 10.

def multiplicar_tabla(num1:int, num2:int, num3:int) -> int:
    """Arma una tabla de multiplicar con los parametros opcionales

    Args:
        num1 (int): Número a multiplicar
        num2 (int): Número inicial de la tabla
        num3 (int): Número final de la tabla

    Returns:
        int: Resultado de la tabla de multiplicar
    """
    for i in range(num2, num3 + 1):
        resultado = num1 * i
        print(f"{num1} x {i} = {resultado}")
    
    return i

multiplicando = int(input("Ingresar el multiplicando: "))
inicio = int(input("Ingresar el inicio de la tabla: "))
fin = int(input("Ingresar el último número a multiplicar: "))

resultado = multiplicar_tabla(multiplicando, inicio, fin)

# Especializar las funciones del punto 1, 2 y 3 para hacerlas reutilizables. Agregar validaciones.


def ingresar_información(mensaje: str, caracter_minimo: int, mensaje_int: str, int_minimo: int, mensaje_float: str, float_minimo: float, mensaje_error_general: str) -> str:
    cadena = input(mensaje)

    while len(cadena) < caracter_minimo:
        print(mensaje_error_general)
        cadena = input(f"{mensaje}(más de 3 caracteres): " )

    num_int = int(input(mensaje_int))
    
    while num_int < int_minimo:
        print(mensaje_error_general)
        num_int = int(input(f"{mensaje_int}(Número positivo): "))

    num_float= float(input(mensaje_float))
    
    while num_float < float_minimo:
        print(mensaje_error_general)
        num_float = float(input(f"{mensaje_float}(Número positivo): "))
    return ingresar_información