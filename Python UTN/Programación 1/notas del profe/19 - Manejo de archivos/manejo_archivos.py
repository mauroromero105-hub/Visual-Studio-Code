#Sistema de alumnos -> nombre, apellido, edad, genero, nota_final

from Funciones import *
import os

lista_alumnos = [
    {"legajo":11111,"nombre":"Mariano","sueldo":750000.50},
    {"legajo":22222,"nombre":"Ana","sueldo":350000.00},
    {"legajo":33333,"nombre":"Pedro","sueldo":450000.75}
]
# 1.Guardarlo en un archivo .json
generar_json("alumnos.json",lista_alumnos)

# 2.Leer un json y llevarlo a mi programa

lista_alumnos = leer_json("alumnos.json")
if lista_alumnos != False:
    mostrar_alumnos(lista_alumnos)
else:
    print("ERROR, No existe el json")

#3.Leer csv

# lista_alumnos = []

# print("ANTES")
# print(lista_alumnos)
# print(leer_csv_alumnos("alumnos.csv",lista_alumnos))
# print("DESPUES")
# mostrar_alumnos(lista_alumnos)

#Guardar csv

lista_alumnos = leer_json("alumnos.json")
if lista_alumnos != False:
    mostrar_alumnos(lista_alumnos)
else:
    print("ERROR, No existe el json")
    
# guardar_csv("alumnos_nuevos.csv",lista_alumnos)



# guardar_csv("empleados.csv",lista_empleados)