#Sistema de alumnos -> nombre, apellido, edad, genero, nota_final

from Funciones import *
#1.Guardarlo en un archivo .json
#generar_json("alumnos.json",lista_alumnos)

#2.Leer un json y llevarlo a mi programa

lista_alumnos = leer_json("alumnos.json")
if lista_alumnos != False:
    print(lista_alumnos)
else:
    print("ERROR, No existe el json")
