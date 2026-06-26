import os
from Funciones import *
import copy

#Tenemos que crear un sistema para agregar alumnos
#1.Cargar Alumno
#2.Mostrar Alumnos
#3.Mostrar Alumnos Promocionados
#4.Mostrar Alumnos Aprobados
#5.Mostrar Alumnos Desaprobados
#6.Mostrar Alumnos con edad entre 18 y 30
#7.Ordenar alumnos por apellido
#8.Salir

lista_alumnos = []
hardcodear_alumnos(lista_alumnos)

while True:
    mostrar_menu()
    opcion = int(input("Su opcion: "))
    while opcion > 8 or opcion < 1:
        opcion = int(input("Reingrese su opcion (1-8): "))
    if opcion == 1:
        if cargar_alumno(lista_alumnos) == True:
            print("Alumno cargado con éxito!")
        else:
            print("Operación cancelada por el usuario")
    elif opcion == 2:
        if mostrar_alumnos(lista_alumnos) == False:
            print("No se pudo obtener la información de los alumnos")
    elif opcion == 3:
        if mostrar_alumnos_por_rango(lista_alumnos,6,10,"nota_final") == False:
            print("No hay alumnos promocionados")
    elif opcion == 4:
        if mostrar_alumnos_por_rango(lista_alumnos,4,5,"nota_fin") == False:
            print("No hay alumnos aprobados")
    elif opcion == 5:
        if mostrar_alumnos_por_rango(lista_alumnos,1,3,"nota_final") == False:
            print("No hay alumnos desaprobados")
    elif opcion == 6:
        if mostrar_alumnos_por_rango(lista_alumnos,18,30,"edad") == False:
            print("No hay alumnos con una edad entre 18 y 30")
    elif opcion == 7:
        #lista_copia = copy.deepcopy(lista_alumnos)
        lista_copia = copy.copy(lista_alumnos)
        ordenar_alumnos_por_apellido(lista_copia)
        mostrar_alumnos(lista_copia)
        del lista_copia
    elif opcion == 8:
        print("Saliendo...")
        break
    input("Toque cualquier boton para continuar...")
    os.system("clear")