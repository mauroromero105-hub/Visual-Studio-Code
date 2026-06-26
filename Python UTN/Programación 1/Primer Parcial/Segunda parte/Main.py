from Funciones import *
from Inputs import*

partidos = carga_de_partido(5)
votos = carga_de_voto(5, 3,)

cant_total_votos = sumar_matriz(partidos, votos)

input("\nIngrese una tecla para continuar...\n")

while True:
    mostrar_menu()
    opcion = ingresar_entero("Su opcion: ","Reingrese opcion (1-8): ",1,8)
    if opcion == 1:
        mostrar_partidos(partidos, votos)
    elif opcion == 2:
        print("")
        ordenar_asc(partidos, votos, False)
    elif opcion == 3:
        porcentaje_5(partidos, votos, cant_total_votos)
    elif opcion == 4:
        porcentaje_10(partidos, votos, cant_total_votos)
    elif opcion == 5:
        mayor_turno(partidos, votos)
    elif opcion == 6:
        mostrar_partidos_superan_promedio(partidos, votos)
    elif opcion == 7:
        buscador_partido(partidos, votos)
    elif opcion == 8:
        print("Saliendo...")
        break
    
    input("Ingrese una tecla para continuar...")


