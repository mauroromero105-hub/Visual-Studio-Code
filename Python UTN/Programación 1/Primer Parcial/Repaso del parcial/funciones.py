def mostrar_menu():
    print("1.Cargar Partidos")
    print("2.Cargar Votos")
    print("3.Mostrar resultados")
    print("4.Partidos con menos del 5 % de votos")
    print("5.Partidos con menos del 10 % de votos")
    print("6.Turno con mayor participación:")
    print("7.Partidos por encima del promedio")
    print("10.Salir")
    
def mostrar_matriz(matriz:list) -> None:
    for fil in range(len(matriz)):
        for col in range(len(matriz[fil])):
            print(f"{matriz[fil][col]}",end=" ")
        print("")

#GENERAL
def crear_matriz(cantidad_filas:int,cantidad_columnas:int,valor_inicial:any) -> list:
    matriz = []
    for i in range(cantidad_filas):
        fila = [valor_inicial] * cantidad_columnas
        #matriz.append(fila)
        matriz += [fila]
        
    return matriz

#GENERAL
def crear_array(cantidad_elementos:int,valor_inicial:any) -> list:
    array = [valor_inicial] * cantidad_elementos
    return array

#CARGAS
#1
def cargar_nombres(array_nombres:list) -> bool:
    if type(array_nombres) == list and len(array_nombres) > 0:
        retorno = True
        for i in range(len(array_nombres)):
            #Usen su propia funcion mágica para cargar string
            nombre_partido = input(f"Ingrese el nombre del partido {i + 1}: ")
            array_nombres[i] = nombre_partido
    else:
        retorno = False

    return retorno 

#2
def cargar_votos(matriz_votos:list,array_nombres:list) -> bool:
    retorno = False
    
    if type(matriz_votos) == list and len(matriz_votos) > 0 and type(array_nombres) == list and len(array_nombres) > 0:
        for fil in range(len(matriz_votos)):
            if type(matriz_votos[fil]) == list:
                print(f"CARGANDO VOTOS PARTIDO {array_nombres[fil]}")
                for col in range(len(matriz_votos[fil])):
                    #Usen su propia funcion mágica para cargar int
                    cantidad_votos = int(input(f"Ingrese la cantidad de votos del turno {col + 1}: "))
                    matriz_votos[fil][col] = cantidad_votos
                    retorno = True
    
    return retorno

#3
def mostrar_resultados(matriz_votos:list,array_nombres:list) -> bool:
    retorno = False
    
    if type(matriz_votos) == list and len(matriz_votos) > 0 and type(array_nombres) == list and len(array_nombres) > 0:
        for i in range(len(array_nombres)):
            if type(matriz_votos[i]) == list:
                mostrar_resultado(array_nombres,matriz_votos,i)
                print("")
                retorno = True

    return retorno

#3
def mostrar_resultado(array_nombres:list,matriz_votos:list,indice:int) -> bool:
    retorno = False
    
    if type(matriz_votos) == list and len(matriz_votos) > 0 and type(array_nombres) == list and len(array_nombres) > 0 and type(matriz_votos[indice]) == list:
        #Pueden llevar estas 3 lineas a una sola función (calcular_porcentaje_votos --> Bien especifico) para ahorrarse un par de lineas
        cantidad_total_votos = sumar_matriz(matriz_votos)
        cantidad_votos_partido = sumar_fila(matriz_votos,indice)
        porcentaje_votos = calcular_porcentaje(cantidad_votos_partido,cantidad_total_votos)
        
        #Que el indice no este fuera de rango
        print(f"PARTIDO: {array_nombres[indice]}")
        #Si lo meten en un for se ahorran una linea de código
        # for col in range(len(matriz_votos[0])):
        #     print(f"CANTIDAD VOTOS TURNO {col + 1}: {matriz_votos[indice][0]}")
        print(f"CANTIDAD VOTOS TURNO 1: {matriz_votos[indice][0]}")
        print(f"CANTIDAD VOTOS TURNO 2: {matriz_votos[indice][1]}")
        print(f"CANTIDAD VOTOS TURNO 3: {matriz_votos[indice][2]}")
        print(f"PORCENTAJE VOTOS: {round(porcentaje_votos,2)} %")
        retorno = True

    return retorno

#3
def calcular_porcentaje(valor_parcial : float | int, valor_total : float | int) -> float | int | str:
    if valor_total != 0:
        porcentaje = (valor_parcial / valor_total) * 100
        
        if porcentaje == int(porcentaje):
            porcentaje = int(porcentaje)
    else:
        porcentaje = "ERROR"
        
    return porcentaje

#Especifica
def calcular_porcentaje_votos(matriz_votos:list,indice:int) -> int | float:
    cantidad_total_votos = sumar_matriz(matriz_votos)
    cantidad_votos_partido = sumar_fila(matriz_votos,indice)
    porcentaje_votos = calcular_porcentaje(cantidad_votos_partido,cantidad_total_votos)
    return porcentaje_votos

#3
#Para saber la cantidad total de votos
def sumar_matriz(matriz:list) -> int | float:
    suma = 0 
    
    if type(matriz) == list:
        for fil in range(len(matriz)):
            suma += sumar_fila(matriz,fil)
    
    return suma

#3
#Para saber la cantidad total de votos de ese partido.
def sumar_fila(matriz:list,indice_fila:int) -> int | float:
    suma = 0 
    
    #VERIFICAR QUE EL INDICE NO ESTE FUERA DE RANGO
    if type(matriz) == list and indice_fila < len(matriz) and indice_fila >= 0:
        if type(matriz[indice_fila]) == list:
            for col in range(len(matriz[indice_fila])):
                if type(matriz[indice_fila][col]) == int or type(matriz[indice_fila][col]) == float:
                    suma += matriz[indice_fila][col]
    
    return suma

#4 y 5

def mostrar_partidos_menos_porcentaje(matriz_votos:list,array_nombres:list,porcentaje_minimo:int|float) -> bool:
    retorno = False
    
    if type(matriz_votos) == list and len(matriz_votos) > 0 and type(array_nombres) == list and len(array_nombres) > 0:
        for i in range(len(matriz_votos)):
            porcentaje = calcular_porcentaje_votos(matriz_votos,i)
            
            if porcentaje < porcentaje_minimo:
                mostrar_resultado(array_nombres,matriz_votos,i)
                print("")
                retorno = True
                
    return retorno

#6
def sumar_columna(matriz:list,indice_columna:int) -> int | float:
    suma = 0 
    
    #VERIFICAR QUE EL INDICE NO ESTE FUERA DE RANGO
    if type(matriz) == list:
        for fil in range(len(matriz)):
            if indice_columna < len(matriz[fil]) and indice_columna >= 0 and type(matriz[fil]) == list:
                if type(matriz[fil][indice_columna]) == int or type(matriz[fil][indice_columna]) == float:
                    suma += matriz[fil][indice_columna]
    
    return suma

def calcular_maximo_columna(matriz:list) -> int | float:
    bandera = False
    
    for col in range(len(matriz[0])):
        suma = sumar_columna(matriz,col)
        
        if bandera == False:
            maximo = suma
            bandera = True
        else:
            if suma > maximo:
                maximo = suma
            
    return maximo

def determinar_turno_mayor_participacion(matriz_votos:list) -> bool:
    if type(matriz_votos) == list:
        retorno = True
        valor_maximo = calcular_maximo_columna(matriz_votos)
        
        print("LOS TURNOS CON MAYOR PARTICIPACION SON: ")
        
        for col in range(len(matriz_votos[0])):
            suma = sumar_columna(matriz_votos,col)
            if valor_maximo == suma:
                print(f"TURNO {col + 1}")
    else:
        retorno = False

    return retorno

#7.
def calcular_promedio(acumulador:int | float, contador: int,mensaje_error:str = "ERROR") -> float | int | str:
    if contador != 0:
        promedio = acumulador / contador
        
        if promedio == int(promedio):
            promedio = int(promedio)
    else:
        promedio = mensaje_error
        
    return promedio

#7.
def mostrar_partidos_encima_promedio(array_nombres:list,matriz_votos:list) -> bool:
    if type(matriz_votos) == list and len(matriz_votos) > 0 and type(array_nombres) == list and len(array_nombres) > 0:
        retorno = True
        cantidad_votos_totales = sumar_matriz(matriz_votos)
        promedio_general = calcular_promedio(cantidad_votos_totales,len(matriz_votos))
        
        print(f"El promedio de los votos fue: {promedio_general} votos\n")
        
        for fil in range(len(matriz_votos)):
            cantidad_votos = sumar_fila(matriz_votos,fil)
            if cantidad_votos > promedio_general:
                mostrar_resultado(array_nombres,matriz_votos,fil) 
                print("")          
    else:
        retorno = False
        
    return retorno

#8

#Frente --> Frente UTN, Frente DOS, Frente Rojo
#Fren --> Frente UTN, Frente DOS, Frente Rojo
#Unidad --> Unidad Azul, Unidad Verde
#U --> Unidad Azul, Unidad Verde

def buscar_partido_por_nombre(nombre_partido:str,matriz_votos:list,array_nombres:list) -> bool:
    retorno = False
    
    if type(matriz_votos) == list and len(matriz_votos) > 0 and type(array_nombres) == list and len(array_nombres) > 0:
        for i in range(len(array_nombres)):
            if nombre_partido == array_nombres[i]:
                mostrar_resultado(array_nombres,matriz_votos,i)
                retorno = True
                
    return retorno

def ordenar_array(array:list) -> bool:
    if type(array) == list and len(array) > 0:
        retorno = True
        for izq in range(len(array) - 1):
            for der in range(izq + 1,len(array)):
                if array[izq] > array[der]:
                    aux = array[izq]
                    array[izq] = array[der]
                    array[der] = aux
    else:
        retorno = False
        
    return retorno

def mostrar_nombres(array_nombres:list) -> bool:
    if type(array_nombres) == list and len(array_nombres) > 0:
        retorno = True
        for i in range(len(array_nombres)):
            print(f"{array_nombres[i]}")
    else:
        retorno = False
        
    return retorno
        

