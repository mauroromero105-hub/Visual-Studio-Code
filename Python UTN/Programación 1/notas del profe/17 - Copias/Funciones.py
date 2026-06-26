import random

def mostrar_menu():
    print("1. Cargar Alumno")
    print("2. Mostrar Alumnos")
    print("3. Mostrar Alumnos Promocionados")
    print("4. Mostrar Alumnos Aprobados")
    print("5. Mostrar Alumnos Desaprobados")
    print("6. Mostrar Alumnos con edad entre 18 y 30")
    print("7. Ordenar alumnos por apellido")
    print("8. Salir")
    
def hardcodear_alumnos(lista_alumnos:list) -> None:
    alumno_uno = {
        "legajo":11111,
        "nombre":"Mariano",
        "apellido":"Fernandez",
        "genero":"Masculino",
        "edad":35,
        "nota_final":8
    }
    
    alumno_dos = {
        "legajo":22222,
        "nombre":"Ana",
        "apellido":"Perez",
        "genero":"Femenino",
        "edad":27,
        "nota_final":5
    }
        
    alumno_tres = {
        "legajo":33333,
        "nombre":"Juan",
        "apellido":"Lopez",
        "genero":"Masculino",
        "edad":24,
        "nota_final":7
    }
    
    lista_alumnos.append(alumno_uno)
    lista_alumnos.append(alumno_dos)
    lista_alumnos.append(alumno_tres)
    
def cargar_alumno(lista_alumnos:list) -> bool:
    #Validar todo lo que crean importante 
    retorno = False
    alumno = {}
    
    print("CARGANDO ALUMNO\n")
    respuesta = cargar_diccionario_alumno(alumno)
    
    if respuesta == True:
        lista_alumnos.append(alumno)
        retorno = True
    
    return retorno

def cargar_diccionario_alumno(alumno:dict) -> bool:
    retorno = False
    #El legajo no se le pide al usuario --> Lo genera el sistema
    alumno["legajo"] = random.randint(11111,99999)
    #Cada dato deberia tener una validación.
    alumno["nombre"] = input("Ingrese el nombre: ")
    alumno["apellido"] = input("Ingrese el apellido: ")
    alumno["edad"] = int(input("Ingrese el edad: "))
    alumno["genero"] = input("Ingrese el genero (masculino/femenino): ")
    alumno["nota_final"] = int(input("Ingrese la nota final (1-10): "))
    
    print("")
    mostrar_alumno(alumno)
    respuesta = input("\n¿Esta seguro de querer cargar este alumno? (si/no):")
    
    if respuesta == "si":
        retorno = True
        
    return retorno

def mostrar_alumnos(lista_alumnos:list) -> bool:
    #Validar todo lo que crean importante
    if type(lista_alumnos) == list and len(lista_alumnos) > 0:
        retorno = True
        print("MOSTRANDO ALUMNOS\n")
        for i in range(len(lista_alumnos)):
            mostrar_alumno(lista_alumnos[i])
            print("")
    else:
        retorno = False
        
    return retorno
        
def mostrar_alumno(alumno:dict) -> bool:
    #Validar todo lo que crean importante
    if type(alumno) == dict:
        retorno = True
        print(f"Legajo: {alumno["legajo"]}")
        print(f"Nombre: {alumno["nombre"]}")
        print(f"Apellido: {alumno["apellido"]}")
        print(f"Edad: {alumno["edad"]} años")
        print(f"Genero: {alumno["genero"]}")
        print(f"Nota final: {alumno["nota_final"]}/10")
    else:
        retorno = False
        
    return retorno

def mostrar_alumnos_por_rango(lista_alumnos:list,minimo:int,maximo:int,clave:str) -> bool:
    #Validar todo lo que crean importante 
    retorno = False
    
    for i in range(len(lista_alumnos)):
        alumno = lista_alumnos[i]
        dato = alumno.get(clave)
        
        if dato != None and (type(dato) == int or type(dato) == float) and dato >= minimo and dato <= maximo:
            mostrar_alumno(alumno)
            print("")
            retorno = True
    
    return retorno

def ordenar_alumnos_por_apellido(lista_alumnos:list) -> bool:
    #Validar todo lo que crean importante 
    if type(lista_alumnos) == list:
        retorno = True
        
        for i in range(len(lista_alumnos) - 1):
            for j in range(i+1,len(lista_alumnos)):
                if lista_alumnos[i]["nombre"] < lista_alumnos[j]["nombre"]:
                    aux = lista_alumnos[i]
                    lista_alumnos[i] = lista_alumnos[j]
                    lista_alumnos[j] = aux
    else:
        retorno = False
        
    return retorno