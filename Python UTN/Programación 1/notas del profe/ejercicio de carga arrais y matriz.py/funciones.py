#GENERAL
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

#CARGA

#MOSTRAR

#ESPECIFICA

def mostrar_alumnos(array_nombres:list,matriz_notas:list) -> bool:
    if type(array_nombres) == list and type(matriz_notas) == list:
        retorno = True
        for i in range(len(array_nombres)):
            print(f"ALUMNO {i + 1}: \n")
            mostrar_alumno(array_nombres,matriz_notas,i)
    else:
        retorno = False
        
    return retorno

# def mostrar_alumnos(array_nombres:list,array_notas_trimestre_uno:list,array_notas_trimestre_dos:list,array_notas_trimestre_tres:list)

def mostrar_alumno(array_nombres:list,matriz_notas:list,indice_alumno:int) -> bool:
    #Validen lo que crean necesario
    if type(array_nombres) == list and type(matriz_notas) == list:
        retorno = True
        print(f"Nombre: {array_nombres[indice_alumno]}")
        print(f"Nota trimestre 1: {matriz_notas[indice_alumno][0]}/10")
        print(f"Nota trimestre 2: {matriz_notas[indice_alumno][1]}/10")
        print(f"Nota trimestre 3: {matriz_notas[indice_alumno][2]}/10\n")
    else:
        retorno = False
        
    return retorno

#FILTROS

#GENERAL
#A la hora de hacer una función --> Es que sea irrompible
def sumar_matriz(matriz_numerica:list) -> int | float:
    suma = 0
    
    if type(matriz_numerica) == list:
        for fil in range(len(matriz_numerica)):
            for col in range(len(matriz_numerica[fil])):
                if type(matriz_numerica[fil][col]) == int or type(matriz_numerica[fil][col]) == float:
                    suma += matriz_numerica[fil][col]
    
    return suma


#GENERAL
def calcular_promedio(acumulador:int | float,contador:int,mensaje_error:str = "NO SE PUEDE DIVIDIR POR CERO") -> float | int | str:
    #Pueden meter un parametro opcional para definir la cantidad de decimales que muestre el promedio
    if contador != 0:
        promedio = round((acumulador / contador),2)
        
        if promedio == int(promedio):
            promedio = int(promedio)
    else:
        promedio = mensaje_error
        
    return promedio

def sumar_columna(matriz_numerica:list,indice_columna:int) -> int | float:
    suma = 0
    
    if type(matriz_numerica) == list and type(indice_columna) == int:
        for fil in range(len(matriz_numerica)):
            # for col in range(len(matriz_numerica[fil])):
            if (len(matriz_numerica[fil]) > indice_columna and indice_columna >= 0) and (type(matriz_numerica[fil][indice_columna]) == int or type(matriz_numerica[fil][indice_columna]) == float):
                suma += matriz_numerica[fil][indice_columna]
    
    return suma


def sumar_fila(matriz_numerica:list,indice_fila:int) -> int | float:
    suma = 0
    
    if type(matriz_numerica) == list and type(indice_fila) == int:
        # for fil in range(len(matriz_numerica)):
        if len(matriz_numerica) > indice_fila and indice_fila >= 0:
            for col in range(len(matriz_numerica[indice_fila])):
                if (type(matriz_numerica[indice_fila][col]) == int or type(matriz_numerica[indice_fila][col]) == float):
                    suma += matriz_numerica[indice_fila][col]
    
    return suma

matriz_notas = [
    [5,7,9],
    [8,5,4],
    [8,9,10],
    [6,3,4],
    [2,3,1]
]

# print(sumar_fila(matriz_notas,0))


def mostrar_alumnos_no_superan_nota_promedio(array_nombres:list,matriz_notas:list,promedio_minimo:float) -> bool:
    #Validar que la función sea dificil de romper --> Pueden usar la IA para testear
    
    retorno = False
    
    for fil in range(len(matriz_notas)):
        #Necesitamos el promedio de cada alumno
        suma_nota = sumar_fila(matriz_notas,fil)
        cantidad_notas = len(matriz_notas[fil])
        promedio_nota = calcular_promedio(suma_nota,cantidad_notas)
        
        if promedio_nota < promedio_minimo:
            retorno = True
            mostrar_alumno(array_nombres,matriz_notas,fil)
            print("")
        
    return retorno
        


# matriz_notas = [
#     [5,7,9],
#     [8,5,4],
#     [8,9,10],
#     [6,3,4],
#     [2,3,1]
# ]

# print(sumar_columna(matriz_notas,100))

# print(calcular_promedio(10,5))
# print(calcular_promedio(10,4))
# print(calcular_promedio(10,3))
# print(calcular_promedio(10,0))
# print(calcular_promedio(10,0,"ERROR"))


# matriz_notas = [
#     [5,7,9],
#     [8,5,4],
#     [8,9,10],
#     [6,3,4],
#     [2,3,1]
# ]

# matriz_alumnos = [
#     ["Mariano",5,7,9],
#     ["Juan",8,5,4],
#     ["Ana",8,9,10],
#     ["Jose",6,3,4],
#     ["Maria",2,3,1]
# ]

# matriz = [
#     ["Mariano",3,4.5],
#     [3.14,"5",None],
#     [13,"Hola Mundo",False]
# ]

# print(sumar_matriz(matriz_notas))
# print(sumar_matriz(matriz_alumnos))
# print(sumar_matriz(matriz))
# print(sumar_matriz("LALALA"))
# print(sumar_matriz(20))
# print(sumar_matriz(None))