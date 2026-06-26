from funciones import *

#Menú

#Necesitamos crear un sistema que me permita guardar las notas de 5 alumnos, cada nota se va a guardar por trimestre

#Matrices de datos con apoyo de vectores paralelos 

# 1. Cargar nombres alumnos
# 2. Cargar notas de cada trimestre
# 3. Mostrar alumnos
# 4. Mostrar promedio de notas
# 5. Promedio notas primer trimestre
# 6. Mostrar nombre de los alumnos que se llevan la materia
# 7. Mostrar nombre de los alumnos que como nota promedio les quedo un aplazo
# 7. Salir

import os
from funciones import *

#HARDCODEADO
array_nombres = ["Mariano","Juan","Ana","Jose","Maria"]
matriz_notas = [
    [5,7,9],
    [8,5,4],
    [8,9,10],
    [6,3,4],
    [2,3,1]
]

#PARA CARGAR
# array_nombres = crear_array(5,"")
# matriz_notas = crear_matriz(5,3,0)

# notas_primer_trimestre = [5,8,8,6,2]
# notas_segundo_trimestre = [7,5,9,3,3]
# notas_tercer_trimestre = [9,4,10,4,1]

# array_edades = [15,14,15,16,17]

# matriz_alumnos = [
#     ["Mariano",5,7,9],
#     ["Juan",8,5,4],
#     ["Ana",8,9,10],
#     ["Jose",6,3,4],
#     ["Maria",2,3,1]
# ]


while True:
    print("1. Cargar nombres alumnos\n2. Cargar notas de cada trimestre\n3. Mostrar alumnos\n4. Mostrar promedio de notas\n5. Mostrar el promedio de las notas del primer trimestre\n6. Mostrar nombre de los alumnos que se llevan la materia\n7. Mostrar nombre de los alumnos que como nota promedio les quedo un aplazo\n8. Salir")

    opcion = int(input("Su opcion: "))
    while opcion > 8 or opcion < 1:
        opcion = int(input("Reingrese su opcion (1-9): "))
    if opcion == 1:
        print("CARGANDO NOMBRES")
    elif opcion == 2:
        print("CARGANDO NOTAS")
    elif opcion == 3:
        mostrar_alumnos(array_nombres,matriz_notas)
    elif opcion == 4:
        suma_notas = sumar_matriz(matriz_notas)
        cantidad_filas = len(matriz_notas)
        cantidad_columnas = len(matriz_notas[0])
        cantidad_notas = cantidad_filas * cantidad_columnas
        promedio_notas = calcular_promedio(suma_notas,cantidad_notas,"Error desconocido")
        print(f"El promedio de notas es: {promedio_notas}")
    elif opcion == 5:
        suma_notas_trimestre_uno = sumar_columna(matriz_notas,0)
        cantidad_alumnos = len(matriz_notas)
        promedio_notas_trimestre_uno = calcular_promedio(suma_notas_trimestre_uno,cantidad_alumnos,"Error desconocido")
        print(f"El promedio de notas del primer trimestre es de : {promedio_notas_trimestre_uno}")
        pass
    elif opcion == 6:
        mostrar_alumnos_no_superan_nota_promedio(array_nombres,matriz_notas,7)
    elif opcion == 7:
        mostrar_alumnos_no_superan_nota_promedio(array_nombres,matriz_notas,4)
    elif opcion == 8:
        print("Saliendo...")
        break
    input("Toque cualquier boton para continuar...")
    os.system("clear")