from Funciones import *
from Preguntas import lista_preguntas

datos_juego = crear_datos_juego()

while(True):
    print("PREGUNTADOS\n0.Temporizador\n1.Jugar\n2.Rankings\n3.Salir")
    print(datos_juego)
    opcion = pedir_numero_consola("Su opcion: ","Opcion invalida ingrese números entre 1-3\nSu opcion:",0,3)
    if opcion == 0:
        pass
        # import time 
        
        # print("TEMPORIZADOR")
        # segundos = 10
        # inicio = time.time()
        # lapso = 1 / FPS
        
        #TEMPORIZADOR ASC
        
        # while True:
        #     actual = time.time()
        #     tiempo_pasando = int(actual - inicio)
        #     print(f"{tiempo_pasando} segundos")
        #     time.sleep(lapso)
        #     os.system('clear')
        #     os.system('clear')
            
        
        #TEMPORIZADOR DESC
        # while segundos != -1:
        #     print(f"{segundos} segundos")
        #     time.sleep(lapso)
        #     os.system('clear')
        #     os.system('clear')
        #     segundos -= 1
        
    if opcion == 1:
        os.system('clear')
        os.system('clear')
        if jugar_preguntados_consola(lista_preguntas,datos_juego) == False:
            print("HAY UN ERROR AL JUGAR LA PARTIDA")
    elif opcion == 2:
        pass
        
    elif opcion == 3:
        print("Saliendo...")
        break
    limpiar_consola()