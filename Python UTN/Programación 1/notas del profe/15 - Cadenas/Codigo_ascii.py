from Funciones import *

#1.Funciones ord() y chr()

#ord(caracter) --> Devuelve el valor ASCII del caracter

# print(ord("a"))#97
# print(ord("A"))#65
# print(ord("z"))#122
# print(ord("Z"))#90
# print(ord(" "))#32
# print(ord("\n"))#10
# print(ord("\t"))#9
# print(ord("\a"))#7
# print(ord("\b"))#8
# # print(ord("Hola"))#ROMPE
# # print(ord())#ROMPE

#chr --> Devuelve el caracter correspondiente al codigo ascii

# print(chr(97))#'a'
# print(chr(90))#'Z'
# print(chr(122))#'z'
# print(chr(64))#'@'
# print(chr(52))#'4'

#1.Creamos una funcion que llene una cadena de caracteres con letras mayusculas aleatorias

# cadena = crear_cadena_aleatoria(4)
# print(cadena)

# # Cuanto tiempo puede tardar en generarme una palabra como por ejemplo "HOLA"

# import time

# contador = 0
# inicio = time.time()

# while True:
#     contador += 1
#     cadena = crear_cadena_aleatoria(4)
#     print(f"contador: {contador} | cadena: {cadena}")
    
#     if cadena == "HOLA":
#         fin = time.time()
#         break
    
# cantidad_segundos = fin - inicio

# print(f'El mono Tardo {contador} intentos en generar la palabra "HOLA"')
# print(f'El mono Tardo {round(cantidad_segundos,2)} segundos en generar la palabra "HOLA"')

# #2. Creamos una función que convierte una cadena minuscula a mayuscula

# # cadena = "hOlA mundO"

# #print(cadena.upper())

# # print(convertir_mayuscula(cadena))

# #print(cadena.upper()) --> NO LOS VAMOS A USAR
# #print(cadena.lower()) --> NO LOS VAMOS A USAR

# #3.Creamos una función que verifica si la cadena sólo tiene numeros enteros positivos

# # print(es_entero("20")) 
# # print(es_entero("20A"))
# # print(es_entero(""))
# # print(es_entero("10 "))
# # print(es_entero("3.14"))
# # print(es_entero("ABC"))

# #Ingresar la nota de un alumno (1-10)

# # nota_alumno = int(input("Ingrese la nota (1-10): "))
# nota_alumno = input("Ingrese la nota: (1-10) ")

# #Lo pueden llevar a otra función verificar_numero()
# # while es_entero(nota_alumno) == False:
# #     print("ERROR NO ES UN NUMERO")
# #     nota_alumno = input("Reingrese la nota: (1-10) ")

# # nota_alumno = int(nota_alumno)

# nota_alumno = verificar_numero(nota_alumno)

# while nota_alumno > 10 or nota_alumno < 1:
#     print("ERROR. EL NUMERO TIENE QUE ESTAR ENTRE 1 y 10")
#     nota_alumno = input("Reingrese la nota (1-10): ")
    
#     #Lo pueden llevar a otra función verificar_numero()
#     nota_alumno = verificar_numero(nota_alumno)

# print(f"Su nota es: {nota_alumno}")



