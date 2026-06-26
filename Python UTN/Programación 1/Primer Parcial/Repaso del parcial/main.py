from funciones import *
import os

array_nombres = crear_array(5,"")
matriz_votos = crear_matriz(5,3,0)
bandera_votos = False
bandera_partidos = False


#HARDCODEO
# bandera_votos = True
# bandera_partidos = True

# array_nombres = ["Frente UTN","Frente DOS","Frente Rojo","Unidad Azul","Unidad Verde"]
# matriz_votos = [
#     [100,200,300],
#     [40,80,150],
#     [30,20,20],
#     [300,400,500],
#     [500,800,700]
# ]

# matriz_votos = [
#     [100,100,100],
#     [100,100,100],
#     [100,100,100],
#     [100,100,100],
#     [100,100,100]
# ]

while True:
    mostrar_menu()
    opcion = int(input("Su opcion: "))
    while opcion > 10 or opcion < 1:
        opcion = int(input("Reingrese su opcion (1-10): "))
    if opcion == 1:
        if cargar_nombres(array_nombres) == True:
            print("Carga realizada con exito!")
            bandera_partidos = True
        else:
            print("Error al realizar la carga!")            
    elif opcion == 2 and bandera_partidos == True:
        if cargar_votos(matriz_votos,array_nombres) == True:
            print("Carga realizada con exito")
            bandera_votos = True
        else:
            print("Hubo un error en la carga")        
    elif opcion == 3 and bandera_votos == True and bandera_partidos == True:
        if mostrar_resultados(matriz_votos,array_nombres) == False:
            print("Error al mostrar los resultados")
    elif opcion == 4 and bandera_votos == True and bandera_partidos == True:
        if mostrar_partidos_menos_porcentaje(matriz_votos,array_nombres,5) == False:
            print("No hay ningun partido con menos del 5% de los votos")
    elif opcion == 5 and bandera_votos == True and bandera_partidos == True:
        if mostrar_partidos_menos_porcentaje(matriz_votos,array_nombres,10) == False:
            print("No hay ningun partido con menos del 10% de los votos")
    elif opcion == 6 and bandera_votos == True and bandera_partidos == True:
        determinar_turno_mayor_participacion(matriz_votos)
    elif opcion == 7 and bandera_votos == True and bandera_partidos == True:
        mostrar_partidos_encima_promedio(array_nombres,matriz_votos)
        pass
    elif opcion == 8 and bandera_votos == True and bandera_partidos == True:
        nombre_partido = input("Ingrese el nombre del partido a buscar: ")
        
        if buscar_partido_por_nombre(nombre_partido,matriz_votos,array_nombres) == False:
            print("No se encontro el partido correspondiente")
    elif opcion == 9 and bandera_votos == True and bandera_partidos == True:
        array_copia = array_nombres.copy()
        ordenar_array(array_copia)
        mostrar_nombres(array_copia)
    elif opcion == 10:
        print("Saliendo...")
        break
    else:
        print(f"No se puede acceder a la opcion {opcion} porque no se cargaron los datos.")
    input("Toque cualquier boton para continuar...")
    os.system("clear")