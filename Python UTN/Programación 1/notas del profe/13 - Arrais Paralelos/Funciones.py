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

def cargar_alumnos(array_nombres:list,array_apellidos:list,array_edades:list,array_notas:list) -> bool:
    if type(array_nombres) == list and type(array_apellidos) == list and type(array_edades) and type(array_notas) == list:
        retorno = True
        for i in range(len(array_nombres)):
            #Usen sus funciones para ingreso de datos
            #ingresar_cadena
            #ingresar_entero
            print(f"Cargando alumno {i + 1}")
            
            nombre = input("Ingrese su nombre: ")
            apellido = input("Ingrese su apellido: ")
            edad = int(input("Ingrese su edad: "))
            nota = int(input(f"Ingrese la nota {i + 1}: (1-10): "))  
            while nota > 10 or nota < 1:
                print("ERROR LA NOTA DEBE SER ENTRE 1 y 10")
                nota = int(input(f"Reingrese la nota {i + 1}: (1-10) "))
            
            array_nombres[i] = nombre
            array_apellidos[i] = apellido
            array_edades[i] = edad
            array_notas[i] = nota
            
            print("\nAlumno cargado con éxito!\n")
    else:
        retorno = False
        
    return retorno

#ESPECIFICA
def mostrar_alumnos(array_nombres:list,array_apellidos:list,array_edades:list,array_notas:list) -> bool:
    if type(array_nombres) == list and type(array_apellidos) == list and type(array_edades) and type(array_notas) == list:
        retorno = True
        for i in range(len(array_nombres)):
            print(f"MOSTRANDO ALUMNO {i + 1}: \n")
            mostrar_alumno(array_nombres,array_apellidos,array_edades,array_notas,i)
    else:
        retorno = False
        
    return retorno

def mostrar_alumno(array_nombres:list,array_apellidos:list,array_edades:list,array_notas:list,i:int) -> None:
    print(f"NOMBRE: {array_nombres[i]}")
    print(f"APELLIDO: {array_apellidos[i]}")
    print(f"EDAD: {array_edades[i]} años")
    print(f"NOTA FINAL: {array_notas[i]}/10\n")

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

#GENERAL-ESPECIFICA
def mostrar_alumnos_por_rango(array_nombres:list,array_apellidos:list,array_edades:list,array_notas:list,minimo:int | float ,maximo:int | float,criterio:str) -> bool:
    retorno = False
    for i in range(len(array_nombres)):
        if criterio == "edad":
            if array_edades[i] >= minimo and array_edades[i] <= maximo:
                mostrar_alumno(array_nombres,array_apellidos,array_edades,array_notas,i)
                retorno = True
        elif criterio == "nota":
            if array_notas[i] >= minimo and array_notas[i] <= maximo:
                mostrar_alumno(array_nombres,array_apellidos,array_edades,array_notas,i)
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

def calcular_promedio(acumulador:int | float, contador:int,mensaje_error:str = "NO SE PUEDE DIVIDIR POR CERO") -> float | str:
    if contador != 0:
        promedio = acumulador / contador
        promedio = round(promedio,2)
    else:
        promedio = mensaje_error
        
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