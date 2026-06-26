from Funciones import *

#Necesitamos un sistema que me permita cargar 5 notas de los alumnos de mi universidad (1 al 10)
#1.Tenemos que mostrar la suma y el promedio total (En un array es re fácil) (X)
#2.Tenemos que mostrar el promedio de notas de los promocionados (X)
#3.Tenemos que mostrar el promedio de notas de los aprobados (X)
#4.Tenemos que mostrar la cantidad de aprobados (X)
#5.Tenemos que mostrar la cantidad de desaprobados (X)
#6.Tenemos que mostrar las notas de los promocionados (X)
#7.Tenemos que mostrar las notas de los aprobados (X)

notas_alumnos = [0] * 5
suma_notas = 0
bandera = False


print(f"Array antes {notas_alumnos}")
if cargar_notas(notas_alumnos) == True:
    print("CARGA REALIZADA CON EXITO!")
else:
    print("ERROR AL CARGAR LAS NOTAS")

#1
suma_notas = sumar_array(notas_alumnos)
contador = len(notas_alumnos)
print(f"Array despues {notas_alumnos}")
promedio_notas = calcular_promedio(suma_notas,contador)

#2
suma_promocionados = sumar_array_por_rango(notas_alumnos,6,10)
contador_promocionados = contar_array_por_rango(notas_alumnos,6,10)
promedio_promocionados = calcular_promedio(suma_promocionados,contador_promocionados)

#3
suma_aprobados = sumar_array_por_rango(notas_alumnos,4,5)
contador_aprobados = contar_array_por_rango(notas_alumnos,4,5)
promedio_aprobados = calcular_promedio(suma_aprobados,contador_aprobados)

#4 --> Ya lo tengo (gracias al 3)
#5
contador_desaprobados = contar_array_por_rango(notas_alumnos,1,3)

print(f"1.La suma total de las notas es: {suma_notas}/50")
print(f"1.El promedio de las notas es de: {promedio_notas}/10")
print(f"2.El promedio de los promocionados es: {promedio_promocionados}")
print(f"3.El promedio de los aprobados es: {promedio_aprobados}")
print(f"4.Cantidad aprobados: {contador_aprobados}")
print(f"5.Cantidad desaprobados: {contador_desaprobados}")
#6
print("6.NOTAS PROMOCIONADOS:\n")
if mostrar_notas_por_rango(notas_alumnos,6,10) == False:
    print("No hay alumnos promocionados")
#7
print("\n7.NOTAS APROBADOS:\n")
if mostrar_notas_por_rango(notas_alumnos,4,5) == False:
    print("No hay alumnos aprobados")
