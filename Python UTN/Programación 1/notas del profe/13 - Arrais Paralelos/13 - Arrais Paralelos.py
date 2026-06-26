#Necesitamos un sistema que me permita cargar 3 alumnos
#Cada alumno tiene
#Nombre (minimo 3 caracteres)
#Apellido (minimo 3 caracteres)
#Edad (18-90)
#Nota Final (1-10)

#1.Mostrar todos los alumnos
#2.Promedio de edades de los alumnos
#3.Promedio de notas de los alumnos
#4.Mostrar la información de los alumnos entre 18 y 30 años
#5.Mostrar la información de los promocionados
#6.Mostrar la información de los aprobados
#7.Mostrar promedio de edad de los alumnos mayores/iguales de 30

from Funciones import *

#ALUMNO
# array_nombres = [0] * 3
# array_apellidos = [0] * 3
# array_edades = [0] * 3
# array_notas = [0] * 3

array_nombres = ["Mariano","Jose","Ana"]
array_apellidos = ["Fernandez","Perez","Gomez"]
array_edades = [25,25,25]
array_notas = [7,4,2]


#cargar_alumnos(array_nombres,array_apellidos,array_edades,array_notas)
#1
mostrar_alumnos(array_nombres,array_apellidos,array_edades,array_notas)

#2
suma_edades = sumar_array(array_edades)
cantidad_alumnos = len(array_edades)
promedio_edades = calcular_promedio(suma_edades,cantidad_alumnos)

#3.
suma_notas = sumar_array(array_notas)
promedio_notas = calcular_promedio(suma_notas,cantidad_alumnos)

#7
suma_edades_mayor_30 = sumar_array_por_rango(array_edades,30,90)
cantidad_alumnos_mayores = contar_array_por_rango(array_edades,30,90)
promedio_mayor_30 = calcular_promedio(suma_edades_mayor_30,cantidad_alumnos_mayores)

#2.
print(f"Promedio edades: {promedio_edades,2} años")
#3.
print(f"Promedio notas: {promedio_notas,2}/10")
#4
print(f"ALUMNOS CON EDAD ENTRE 18 y 30 AÑOS:\n")
if mostrar_alumnos_por_rango(array_nombres,array_apellidos,array_edades,array_notas,18,30,"edad") == False:
    print("No hay ningun alumno entre 18 y 30 años")  
#5
print(f"ALUMNOS PROMOCIONADOS:\n")
if mostrar_alumnos_por_rango(array_nombres,array_apellidos,array_edades,array_notas,6,10,"nota") == False:
    print("No hay ningun alumno promocionado")  
#6
print(f"ALUMNOS APROBADOS:\n")
if mostrar_alumnos_por_rango(array_nombres,array_apellidos,array_edades,array_notas,4,5,"nota") == False:
    print("No hay ningun alumno aprobado")   
#7
print(f"El promedio de edades de alumnos mayores/iguales a 30 es de: {promedio_mayor_30}")