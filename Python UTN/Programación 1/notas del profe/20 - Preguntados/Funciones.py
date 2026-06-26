import random
import os
import time
from Constantes import *
import datetime


#EN WINDOWS ES cls en vez de clear

#ESPECIFICA --> SOLO CONSOLA
def limpiar_consola():
    input("Ingrese cualquier boton para continuar...")
    os.system('clear') #MAC/LINUX
    os.system('clear')
    #os.system('cls') #WINDOWS

#ESPECIFICA --> SOLO CONSOLA
def pedir_numero_consola(mensaje:str,mensaje_error:str,minimo:int,maximo:int) -> int:
    numero_ingresado = int(input(mensaje))
    while numero_ingresado > maximo or numero_ingresado < minimo:
        numero_ingresado = int(input(mensaje_error))
    return numero_ingresado

#ESPECIFICA
def crear_datos_juego() -> dict:
    datos_juego = {
        "nombre":"",
        "tiempo_restante":TIEMPO_TOTAL,
        "puntuacion":0,
        "cantidad_vidas":CANTIDAD_VIDAS,
        "indice":0
        #Pueden guardar la pregunta actual en los datos del juego en vez del indice
    }
    
    return datos_juego

#ESPECIFICA
def mostrar_pregunta_consola(pregunta_actual:dict) -> bool:
    if type(pregunta_actual) == dict:
        retorno = True
        print(f"{pregunta_actual.get("descripcion","Dato no encontrado")}\n")
        print(f"1.{pregunta_actual.get("respuesta_1","Dato no encontrado")}")
        print(f"2.{pregunta_actual.get("respuesta_2","Dato no encontrado")}")
        print(f"3.{pregunta_actual.get("respuesta_3","Dato no encontrado")}\n")
    else:
        retorno = False
        
    return retorno

def jugar_preguntados_consola(lista_preguntas:list,datos_juego:dict) -> bool:
    #El tiempo en el juego en consola esta un poco limitado --> Lo podemos implementar pero no va a quedar muy bien
    
    if type(lista_preguntas) == list and len(lista_preguntas) > 0 and type(datos_juego) == dict:
        retorno = True
        
        mezclar_lista(lista_preguntas)
        #La partida termina cuando
        #Me quedo sin vidas (X)
        #Me quedo sin tiempo
        
        #Necesitamos setear un tiempo de inicio 
        inicio = time.time()
        
        while datos_juego.get("cantidad_vidas",0) != 0 and datos_juego.get("tiempo_restante",0) > 0:
            pregunta_actual = obtener_pregunta_actual(datos_juego,lista_preguntas)
            mostrar_datos_juego_consola(datos_juego)
            mostrar_pregunta_consola(pregunta_actual)
            respuesta = pedir_numero_consola("Su opcion: ","ERROR (1-3)\nSu opcion: ",1,3)
            verificar_respuesta(pregunta_actual,datos_juego,respuesta)
            mostrar_resultado_consola(pregunta_actual,respuesta)
            pasar_pregunta(datos_juego,lista_preguntas)
            actualizar_tiempo(inicio,time.time(),datos_juego)
        
        terminar_juego(datos_juego)
    else:
        retorno = False
        
    return retorno

def obtener_pregunta_actual(datos_juego:dict,lista_preguntas:list) -> dict | None:
    if type(datos_juego) == dict and type(lista_preguntas) == list and len(lista_preguntas) > 0 and datos_juego.get("indice") != None:
        indice = datos_juego.get("indice")
        pregunta = lista_preguntas[indice]
    else:
        pregunta = None
        
    return pregunta    

def modificar_vida(datos_juego:dict,incremento:int) -> bool:
    if type(datos_juego) == dict and datos_juego.get("cantidad_vidas") != None:
        retorno = True
        datos_juego["cantidad_vidas"] += incremento
    else:
        retorno = False
        
    return retorno

def modificar_puntuacion(datos_juego:dict,incremento:int) -> bool:
    if type(datos_juego) == dict and datos_juego.get("puntuacion") != None:
        retorno = True
        datos_juego["puntuacion"] += incremento
    else:
        retorno = False
        
    return retorno

def mostrar_datos_juego_consola(datos_juego:dict) -> bool:
    print(f"TIEMPO RESTANTE: {datos_juego.get("tiempo_restante","Dato erroneo")} segundos")
    print(f"VIDAS: {datos_juego.get("cantidad_vidas","Dato erroneo")}")
    print(f"PUNTACION: {datos_juego.get("puntuacion","Dato erroneo")} puntos\n")
    
def mostrar_resultado_consola(pregunta_actual:dict,respuesta:int) -> bool:
    if type(pregunta_actual) == dict and pregunta_actual.get("respuesta_correcta") != None:
        retorno = True
        os.system('clear') #EN WINDOWS ES cls
        os.system('clear')
        if respuesta == pregunta_actual.get("respuesta_correcta"):
            print("RESPUESTA CORRECTA")
        else:
            print("RESPUESTA INCORRECTA")
        limpiar_consola()
    else:
        retorno = False
        
    return retorno

def verificar_respuesta(pregunta_actual:dict,datos_juego:dict,respuesta:int):
    if type(pregunta_actual) == dict and pregunta_actual.get("respuesta_correcta") != None:
        retorno = True
        if respuesta == pregunta_actual.get("respuesta_correcta"):
            modificar_puntuacion(datos_juego,100)
        else:
            modificar_puntuacion(datos_juego,-25)
            modificar_vida(datos_juego,-1)
    else:
        retorno = False
        
    return retorno

def pasar_pregunta(datos_juego:dict,lista_preguntas:list) -> bool:
    if type(datos_juego) == dict and datos_juego.get("indice") != None:
        retorno = True
        datos_juego["indice"] += 1
        verificar_indice(datos_juego,lista_preguntas)
    else:
        retorno = False 
        
    return retorno

def verificar_indice(datos_juego:dict,lista_preguntas:list) -> None:
    if datos_juego["indice"] == len(lista_preguntas):
        datos_juego["indice"] = 0
        mezclar_lista(lista_preguntas)
        
def mezclar_lista(lista_preguntas:dict) -> bool:
    if type(lista_preguntas) == list and len(lista_preguntas):
        retorno = True
        random.shuffle(lista_preguntas)
    else:
        retorno = False
    
    return retorno

def reiniciar_estadisticas(datos_juego:dict) -> bool:
    if type(datos_juego) == dict:
        retorno = True
        datos_juego.update({
            "tiempo_total":TIEMPO_TOTAL,
            "puntuacion":0,
            "cantidad_vidas":CANTIDAD_VIDAS,
        })
    else:
        retorno = False
    
    return retorno

def terminar_juego(datos_juego:dict) -> bool:
    if type(datos_juego) == dict:
        print("GAME OVER\n")
        datos_juego["nombre"] = input("Ingrese su nombre: ")
        #Guardar el ranking --> Lo hacen ustedes (json o csv)       
        mostrar_resultados(datos_juego)
        reiniciar_estadisticas(datos_juego)
        retorno = True
    else:
        retorno = False

    return retorno
        
def mostrar_resultados(datos_juego:dict) -> bool:
    if type(datos_juego) == dict:
        retorno = True
        print(f"PARTIDA FINALIZADA EL DIA: {datetime.datetime.now()}")
        print(f"NOMBRE: {datos_juego.get("nombre","No encontrado")}")
        print(f"PUNTUACION TOTAL: {datos_juego.get("puntuacion","No encontrado")} PUNTOS")
    else:
        retorno = False
        
    return retorno

def actualizar_tiempo(tiempo_inicio:float,tiempo_actual:float,datos_juego:dict) -> bool:
    if type(datos_juego) == dict:
        retorno = True
        tiempo_transcurrido = int(tiempo_actual - tiempo_inicio)
        datos_juego["tiempo_restante"] = TIEMPO_TOTAL - tiempo_transcurrido
    else:
        retorno = False
        
    return retorno

    # print(f"TIEMPO PARTIDA: {TIEMPO_TOTAL}")
    # print(f"Tiempo transcurrido: {tiempo_transcurrido} segundos")
    # print(f"TIEMPO RESTANTE: {tiempo_restante}")
    
