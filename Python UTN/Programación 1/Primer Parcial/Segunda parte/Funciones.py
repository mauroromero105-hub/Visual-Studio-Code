def mostrar_menu():
    print(f"1.Mostrar los partidos\n2.Mostrar los partidos(Ordenados)\n3.Mostrar partidos con menos del 5% de votos\n4.Mostrar partidos con menos del 10% de votos\n5.Turno con mayor voto\n6.Partidos por encima del promedio\n7.Mostrar partido por nombre\n8.Salir")

def mostrar_partido(array_nombres:list,matriz_voto:list,indice_partido:int) -> bool:
    if type(array_nombres) == list and type(matriz_voto) == list:
        retorno = True
        print(f"PARTIDO: {array_nombres[indice_partido]}")
        print(f"VOTACIÓN TURNO 1: {matriz_voto[indice_partido][0]}")
        print(f"VOTACIÓN TURNO 2: {matriz_voto[indice_partido][1]}")
        print(f"VOTACIÓN TURNO 3: {matriz_voto[indice_partido][2]}\n")
    else:
        retorno = False
        
    return retorno

def mostrar_partidos(array_nombres:list,matriz_notas:list) -> bool:
    if type(array_nombres) == list and type(matriz_notas) == list:
        retorno = True
        for i in range(len(array_nombres)):
            print(f"PARTIDO {i + 1}: \n")
            mostrar_partido(array_nombres,matriz_notas,i)
    else:
        retorno = False
        
    return retorno

def ordenar_asc(arreglo:list, matriz:list, desc = False,) -> list:
    if not desc:
        for i in range(len(arreglo) - 1):
            for j in range(i + 1, len(arreglo)):
                if arreglo[i] > arreglo[j]:
                    temp = arreglo[i]
                    arreglo[i] = arreglo[j]
                    arreglo[j] = temp
    for i in range(len(arreglo)):
        mostrar_partido(arreglo, matriz, i)
    return i

def convertir_a_mayusculas(texto:str) -> str:
    resultado = ""
    for str in texto:
        codigo = ord(str)
        if codigo >= 97 and codigo <= 122:
            str = chr(codigo - 32)
        resultado = resultado + str
    return resultado

def buscador_partido(partidos:list, votos:list) -> bool:
    repetir = True
    while repetir:
        nombre = input("Ingrese el nombre del partido (o 'salir' para terminar): ")
        nombre_mayus = convertir_a_mayusculas(nombre)
        if nombre_mayus == "SALIR":
            repetir = False
            break
        else:
            encontrado = False
            for i in range(len(partidos)):
                partido_mayus = convertir_a_mayusculas(partidos[i])
                if partido_mayus == nombre_mayus:
                    encontrado = True
                    mostrar_partido(partidos, votos, i)
                    break
            if not encontrado:
                print("Error: el nombre ingresado no existe. Intente nuevamente.\n")
        pregunta = input(f"Quiere buscar otro partido(S/N): ")
        if pregunta == "N" or pregunta == "n":
            break
        elif pregunta == "S" or pregunta == "s":
            pass
        else:
            print("Error, reingrese nuevamente")
            pass

def mostrar_partidos_menor_5(partidos:list, votos:list) -> list:
    total = sumar_matriz(partidos, votos)
    menores_a_5 = porcentaje_5(partidos, votos, total)
    
    return menores_a_5

def sumar_matriz(partidos:list, votos:list) -> int | float:
    total_general = 0
    for i in range(len(partidos)):
        for j in range(len(votos[i])):
            total_general = total_general + votos[i][j]
    
    return total_general

def sumar_votos_partido(partidos:list, votos:list) -> int | float:
    for i in range(len(partidos)):
        suma_partido = 0
        for j in range(len(votos[i])):
            suma_partido = suma_partido + votos[i][j]
    return suma_partido

def porcentaje_5(partidos:list, votos:list, total_votos:int|float) -> float:
    bandera = False

    for i in range(len(partidos)):
        suma_partido = 0
        for j in range(len(votos[i])):
            suma_partido = suma_partido + votos[i][j]
        porcentaje = (suma_partido * 100) / total_votos
        if porcentaje <= 5:
            bandera = True
            mostrar_partido(partidos, votos, i)
            print(f"TOTAL DE VOTOS: {suma_partido} ({porcentaje:.2f}%)\n")
    if not bandera:
        print(f"Error, no se encontró partido con menos del 5% de los votos")

def porcentaje_10(partidos:list, votos:list, total_votos:int|float) -> float:
    bandera = False

    for i in range(len(partidos)):
        suma_partido = 0
        for j in range(len(votos[i])):
            suma_partido = suma_partido + votos[i][j]
        porcentaje = (suma_partido * 100) / total_votos
        if 5 < porcentaje <= 10:
            bandera = True
            mostrar_partido(partidos, votos, i)
            print(f"TOTAL DE VOTOS: {suma_partido} ({porcentaje:.2f}%)\n")
    if not bandera:
        print(f"Error, no se encontró partido mayor a 5% y menor al 10% de los votos ")

def mayor_turno(partidos:list, votos:list) -> list:
    mayor = 0
    for i in range(len(partidos)):
        for j in range(len(votos[i])):
            if votos[i][j] > mayor:
                mayor = votos[i][j]

    for i in range(len(partidos)):
        for j in range(len(votos[i])):
            if votos[i][j] == mayor:
                print(f"\nPARTIDO: {partidos[i]}\nTURNO: {j + 1}\nVOTOS: {votos[i][j]}\n")

def sacar_promedio(partidos:list, votos:list) -> int | float:
    total_general = sumar_matriz(partidos, votos)
    cantidad_turnos = len(partidos) * len(votos[0])
    promedio = total_general / cantidad_turnos
    return promedio

def mostrar_partidos_superan_promedio(partidos:list, votos:list) -> list:
    promedio = sacar_promedio(partidos, votos)
    print(f"\nPromedio general de votos: {promedio:.2f}")
    print("Partidos que superan el promedio:\n")

    bandera = False
    for i in range(len(partidos)):
        suma_partido = 0
        for j in range(len(votos[i])):
            suma_partido = suma_partido + votos[i][j]
        if suma_partido > promedio:
            bandera = True
            mostrar_partido(partidos, votos, i)
            print(f"TOTAL DE VOTOS: {suma_partido}\n")
    if not bandera:
        print("ERROR: Ningún partido superó el promedio general de votos.\n")
