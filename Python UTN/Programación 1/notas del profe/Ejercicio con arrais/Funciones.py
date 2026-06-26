def cargar_notas(array_notas:list) -> bool:
    if type(array_notas) == list and len(array_notas) > 0:
        for i in range(len(array_notas)):
            nota = int(input(f"Ingrese la nota {i + 1}: (1-10) "))  
            while nota > 10 or nota < 1:
                print("ERROR LA NOTA DEBE SER ENTRE 1 y 10")
                nota = int(input(f"Reingrese la nota {i + 1}: (1-10) "))
            array_notas[i] = nota
        retorno = True
    else:
        retorno = False
        
    return retorno

#YA EXISTE --> LEN()
def contar_array(array:list) -> int:
    pass

# #ESPECIFICAS
# def contar_promocionados(array_notas:list) -> int:
#     contador = 0
    
#     for i in range(len(array_notas)):
#         if array_notas[i] >= 6:
#             contador += 1
    
#     return contador

# #ESPECIFICAS
# def contar_aprobados(array_notas:list) -> int:
#     contador = 0
    
#     for i in range(len(array_notas)):
#         if array_notas[i] >= 4 and array_notas[i] <= 5:
#             contador += 1
    
#     return contador

#GENERAL
def contar_array_por_rango(array:list,minimo:int | float,maximo:int | float) -> int:
    contador = 0
    if type(array) == list:
        for i in range(len(array)):
            if array[i] >= minimo and array[i] <= maximo:
                contador += 1
    
    return contador

#GENERAL
def sumar_array_por_rango(array:list,minimo:int | float,maximo:int | float) -> int | float:
    suma = 0
    
    if type(array) == list:
        for i in range(len(array)):
            if type(array[i]) == int or type(array[i]) == float:
                if array[i] >= minimo and array[i] <= maximo:
                    suma += array[i]
            
    return suma

#GENERAL-ESPECIFICA
def mostrar_notas_por_rango(array_notas:list,minimo:int,maximo:int) -> bool:
    retorno = False
    for i in range(len(array_notas)):
        if array_notas[i] >= minimo and array_notas[i] <= maximo:
            print(f"Nota Alumno {i + 1}: {array_notas[i]}")
            retorno = True
    
    return retorno

# array_notas = [5,7,8,4,10]

# print(sumar_array_por_rango(array_notas,6,10))
# print(sumar_array_por_rango(array_notas,4,5))

# array_edades = [20,25,33,34,27]

# #CONTAR LA CANTIDAD DE EMPLEADOS QUE ESTAN EN LOS 30'
# #print(contar_array_por_rango(array_edades,30,39))
# #CONTAR LA CANTIDAD DE EMPLEADOS QUE ESTAN EN LOS 20'
# #print(contar_array_por_rango(array_edades,20,29))
# # print(contar_array_por_rango(array_notas,6,10))
# # print(contar_array_por_rango(array_notas,4,5))


#YA EXISTE --> PRINT()
def imprimir_texto(texto:str) -> None:
    print(texto)
        
def sumar_array(array:list) -> int | float:
    suma = 0
    
    if type(array) == list:
        for i in range(len(array)):
            if type(array[i]) == int or type(array[i]) == float:
                suma += array[i]
            
    return suma

def calcular_promedio(acumulador:int | float, contador:int) -> float | str:
    if contador != 0:
        promedio = acumulador / contador
    else:
        promedio = "NO SE PUEDE DIVIDIR POR CERO"
        
    return promedio

# array_notas = [5,7,8,9,10]
# array_edades = [20,25,33,34,27]
# array_sueldos = [666666.66,324212.68,909293.50,922422.0,1234212.55]
#array = ["Mariano",3.14,10,5,"Jose",False,None]
# array = ["Mariano","Mariano","Mariano"]


# print(sumar_array(array_notas))
# print(sumar_array(array_edades))
# print(sumar_array(array_sueldos))
# print(sumar_array(array))
# print(sumar_array(20))
# print(sumar_array("Hola Mundo"))