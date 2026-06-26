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
    else:
        retorno = False
    
    return retorno