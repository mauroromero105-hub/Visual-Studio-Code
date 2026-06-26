from Funciones import*

def ingresar_nombre(mensaje: str, mensaje_error: str, error_cantidad:str, cantidad_minima: int) -> str:
    bandera = False
    while not bandera:
        cadena = input(mensaje)

        if len(cadena) < cantidad_minima:
            print(error_cantidad)
            continue

        bandera = True
        for auxiliar in cadena:
            codigo = ord(auxiliar)
            if not ((codigo >= 65 and codigo <= 90) or (codigo >= 97 and codigo <= 122) or codigo == 32):
                bandera = False
                break

        if not bandera:
            print(mensaje_error)
    
    return cadena

def ingresar_entero(mensaje: str, mensaje_error: str, minimo: int, maximo: int) -> int:
    valido = False
    while not valido:
        entrada = input(mensaje)

        if len(entrada) == 0:
            valido = False
        else:
            valido = True
            for auxiliar in entrada:
                if auxiliar < '0' or auxiliar > '9':
                    valido = False
                    break

        if not valido:
            print("Error: debe ingresar solo números enteros.")
            continue

        numero = 0
        for auxiliar in entrada:
            numero = numero * 10 + (ord(auxiliar) - 48)
        
        if numero < minimo or numero > maximo:
            print(mensaje_error)
            valido = False
    return numero

def crear_array(cantidad_elementos:int) -> list:
    array = [None] * cantidad_elementos
    return array

def crear_matriz(cantidad_filas:int,cantidad_columnas:int) -> list:
    matriz = []
    for i in range(cantidad_filas):
        fila = [None] * cantidad_columnas
        matriz += [fila]
    return matriz

def cargar_matriz_votos(matriz) -> int:
    for fil in range(len(matriz)):
        print(f"\nCargue los votos del Partido {fil + 1}")
        for col in range(len(matriz[fil])):
            numero_valido = False
            while not numero_valido:
                entrada = input(f"Ingrese la cantidad de votos del turno {col + 1}: ")
                numero_valido = True
                if len(entrada) == 0:
                    numero_valido = False
                else:
                    for auxiliar in entrada:
                        if auxiliar < '0' or auxiliar > '9':
                            numero_valido = False
                            break
                if not numero_valido:
                    print("Error: ingrese solo números enteros positivos.")
            
            numero = 0
            for auxiliar in entrada:
                numero = numero * 10 + (ord(auxiliar) - 48)
            
            matriz[fil][col] = numero
    return matriz

def carga_de_partido(cantidad_partidos:int):
    arrais = crear_array(cantidad_partidos)
    for i in range(cantidad_partidos):
        print(f"\n--Ingrese el partido {i + 1}--\n")
        arrais[i] = ingresar_nombre("Ingresar nombre del partido: ", "Error, caracteres invalidos (Solo letra y espacios)","Error, caracter insuficiente", 3)
    datos_partido = arrais

    return datos_partido

def carga_de_voto(cantidad_partidos:int, turnos:int):
    matriz = crear_matriz(cantidad_partidos, turnos)
    datos = cargar_matriz_votos(matriz)
    return datos

