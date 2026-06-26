from Funciones import *

def mostrar_matriz(matriz:list) -> None:
    for fil in range(len(matriz)):
        for col in range(len(matriz[fil])):
            print(f"{matriz[fil][col]}",end=" ")
        print("")        



#Ejemplo lista_2 = lista_1

# lista_numeros = [2,4,5,7,8] #0x20 (mismo id)
# lista_copia = lista_numeros #0x20 (mismo id)

# print(f"id lista_numeros = {id(lista_numeros)}")
# print(f"id lista_copia = {id(lista_copia)}")

# print("ANTES DE MODIFICAR")

# print(f"lista_numeros = {lista_numeros}")
# print(f"lista_copia = {lista_copia}")

# lista_numeros[0] = 20
# lista_copia[2] = 50
# lista_numeros[3] = 70

# print("DESPUES DE MODIFICAR")

# print(f"lista_numeros = {lista_numeros}")
# print(f"lista_numeros_dos = {lista_copia}")

#Aplicar una copia superficial 

import copy

# lista_numeros = [2,4,5,7,8] #0x20 

# #Aplicando una copia superficial
# lista_copia = lista_numeros.copy() #0x35 (distinto id)
# # lista_copia = copy.copy(lista_numeros)

# print(f"id lista_numeros = {id(lista_numeros)}")
# print(f"id lista_copia = {id(lista_copia)}")

# print("ANTES DE MODIFICAR")

# print(f"lista_numeros = {lista_numeros}")
# print(f"lista_copia = {lista_copia}")

# lista_numeros[0] = 20
# lista_copia[2] = 50
# lista_numeros[3] = 70

# print("DESPUES DE MODIFICAR")

# print(f"lista_numeros = {lista_numeros}")
# print(f"lista_numeros_dos = {lista_copia}")

#Para copiar un array unidimensional alcanza y sobra la copia superficial
#Pero a la hora de tener objetos un poco más complejos como por ejemplo una matriz o una lista de diccionarios, conjuntos de datos que se puedan modificar que dentro de si tambien tengan conjuntos de datos que se pueden modificar

#Primer ejemplo una matriz

# matriz_a = [
#     [2,3,5],
#     [5,4,3],
#     [9,8,7]
# ]

# # matriz_b = matriz_a.copy()
# matriz_b = copy.deepcopy(matriz_a)

# print(f"id matriz_a = {id(matriz_a)}")
# print(f"id matriz_a fila 0 = {id(matriz_a[0])}")
# print(f"id matriz_a fila 1 = {id(matriz_a[1])}")
# print(f"id matriz_a fila 2 = {id(matriz_a[2])}")

# print(f"id matriz_b = {id(matriz_b)}")
# print(f"id matriz_b fila 0 = {id(matriz_b[0])}")
# print(f"id matriz_b fila 1 = {id(matriz_b[1])}")
# print(f"id matriz_b fila 2 = {id(matriz_b[2])}")

# print("ANTES DE MODIFICAR")

# print("MATRIZ A:")
# mostrar_matriz(matriz_a)
# print("MATRIZ B:")
# mostrar_matriz(matriz_b)

# matriz_a[0][0] = -2
# matriz_b[1][1] = -4
# matriz_a[2][2] = -7

# print("DESPUES DE MODIFICAR")

# print("MATRIZ A:")
# mostrar_matriz(matriz_a)
# print("MATRIZ B:")
# mostrar_matriz(matriz_b)

#EJEMPLO APLICANDO LISTA DE DICCIONARIOS

# lista_alumnos = []
# hardcodear_alumnos(lista_alumnos)
# #Shallow copy
# #lista_copia = lista_alumnos.copy()
# #Deep copy
# lista_copia = copy.deepcopy(lista_alumnos)

# lista_copia[0]["nombre"] = "Mario"
# lista_alumnos[1]["nota_final"] = 10
# lista_copia[2]["edad"] = 40

# print("LISTA ORIGINAL")
# mostrar_alumnos(lista_alumnos)

# print("LISTA COPIA")
# mostrar_alumnos(lista_copia)

#Van a aplicar una copia profunda cuando tengan una lista de diccionarios , una matriz , lista de sets , un diccionario que dentro tenga otro diccionario, etc , una coleccion mutable de elementos que dentro de si tenga otra coleccion mutable de elementos y estos los tengan que modificar (cambiar sus valores)

#Van a aplicar una copia superficial cuando tengan una lista unidimensional, un solo diccionario, un solo set, etc y tengan que modificar.
#O tambien van a usar una copia superficial cuando tengan por ejemplo una matriz o una lista de diccionarios que no vayan a modificar sus elementos internos pero si el orden (ordenamiento)