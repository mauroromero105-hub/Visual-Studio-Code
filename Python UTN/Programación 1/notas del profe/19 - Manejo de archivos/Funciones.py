import json
import os

#1.Guardar un archivo .json
def generar_json(nombre_archivo:str,lista:list) -> bool:
    if type(lista) == list and len(lista) > 0:
        retorno = True
        with open(nombre_archivo,"w",encoding="utf-8") as archivo:
            json.dump(lista,archivo,indent=4)
        del archivo
    else:
        retorno = False
    
    return retorno

#2.Leer json
def leer_json(nombre_archivo:str) -> any:
    if os.path.exists(nombre_archivo):
        with open(nombre_archivo,"r",encoding="utf-8") as archivo:
            retorno = json.load(archivo)
        del archivo
    else:
        retorno = False
    
    return retorno

def crear_diccionario_alumno(linea:str,lista_valores:list) -> dict | None:
    if type(linea) == str and type(lista_valores) == list:
        mi_alumno = {}
        mi_alumno["nombre"] = lista_valores[0]
        mi_alumno["apellido"] = lista_valores[1]
        mi_alumno["edad"] = int(lista_valores[2])
        mi_alumno["genero"] = lista_valores[3]
        mi_alumno["nota_final"] = int(lista_valores[4])
    else:
        mi_alumno = None
    
    return mi_alumno

#3.Leer csv --> Parser (convertir una linea de un archivo en un objeto o dato de mi sistema)
#ESPECIFICA --> Solo funciona para alumnos
def leer_csv_alumnos(nombre_archivo:str,lista_alumnos:list) -> bool:
    if os.path.exists(nombre_archivo) and type(lista_alumnos) == list:
        with open(nombre_archivo,"r",encoding="utf-8") as archivo:
            #FALSA LECTURA --> Saco la cabecera
            archivo.readline()
            
            for linea in archivo:
                linea = reemplazar_caracteres(linea,"\n","")
                lista_valores = separar_cadena(linea,",")
                mi_alumno = crear_diccionario_alumno(linea,lista_valores)
                lista_alumnos.append(mi_alumno)
        retorno = True
        del archivo
    else:
        retorno = False
        
    return retorno

#4.Guardar csv --> General
def guardar_csv(nombre_archivo:str,lista_diccionarios:list) -> bool:
    if type(lista_diccionarios) == list and len(lista_diccionarios) > 0:
        retorno = True
        diccionario = lista_diccionarios[0] 
        cabecera = crear_cabecera(diccionario)
        with open(nombre_archivo,"w",encoding="utf-8") as archivo:
            archivo.write(f"{cabecera}\n")
            
            for i in range(len(lista_diccionarios)):
                dato = crear_dato_csv(lista_diccionarios[i])
                if i == len(lista_diccionarios) - 1:
                    archivo.write(f"{dato}")
                else:
                    archivo.write(f"{dato}\n")
        del archivo
    else:
        retorno = False
        
    return retorno

def crear_cabecera(diccionario:dict,separador:str = ",") -> str:
    lista_claves = list(diccionario.keys())
    #cabecera = ",".join(lista_claves)
    cabecera = unir_cadena(lista_claves,separador)
    return cabecera

def crear_dato_csv(diccionario:dict,separador:str = ",") -> str:
    lista_valores = list(diccionario.values())
    #Si usan join tienen que convertir cada dato en str
    dato = unir_cadena(lista_valores,separador)
    return dato

def mostrar_alumnos(lista_alumnos:list) -> bool:
    if type(lista_alumnos) == list and len(lista_alumnos) > 0:
        retorno = True
        for i in range(len(lista_alumnos)):
            mostrar_alumno(lista_alumnos[i])
            print("")
    else:
        retorno = False
        
    return retorno

def mostrar_alumno(alumno:dict) -> bool:
    if type(alumno) == dict:
        retorno = True
        print(f"Nombre: {alumno.get("nombre","No encontrado")}")
        print(f"Apellido: {alumno.get("apellido","No encontrado")}")
        print(f"Edad: {alumno.get("edad","No encontrado")} años")
        print(f"Genero: {alumno.get("genero","No encontrado")}")
        print(f"Nota Final: {alumno.get("nota_final","No encontrado")}/10")
    else:
        retorno = False
        
    return retorno 

def reemplazar_caracteres(cadena:str,caracter_viejo:str,caracter_nuevo:str) -> str:
    cadena_nueva = ""
    
    #Validar lo crean importante
    for i in range(len(cadena)):
        if cadena[i] == caracter_viejo:
            cadena_nueva += caracter_nuevo
        else:
            cadena_nueva += cadena[i]
            
    return cadena_nueva

def separar_cadena(cadena:str,separador:str) -> list:
    lista_separada = []
    cadena_nueva = ""
    if type(cadena) == str and (type(separador) == str and len(separador) == 1):
        for i in range(len(cadena)):
            if cadena[i] == separador:
                lista_separada.append(cadena_nueva)
                cadena_nueva = ""
            else:
                cadena_nueva += cadena[i]
        lista_separada.append(cadena_nueva)
    
    return lista_separada

def unir_cadena(lista:list,separador:str) -> str:
    cadena_nueva = ""
    
    for i in range(len(lista)):
        if i == len(lista) - 1:
            cadena_nueva += f"{str(lista[i])}"
        else:
            cadena_nueva += f"{str(lista[i])}{separador}"
        
    return cadena_nueva