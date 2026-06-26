#Ejemplo 1: Tengo que ingresar una contraseña para ingresar al sistema (utn678)

#NO

# if clave == "utn678":
#     print("Clave Correcta")
# else:
#     print("Clave incorrecta")

# clave = input("Ingrese su clave: ")
# cantidad_intentos = 0

# #Dentro del while poner el POSIBLE ERROR que pueda ocurrir
# #while POSIBLE ERROR
# while clave != "utn678":
#     cantidad_intentos += 1 
#     print("CONTRASEÑA INCORRECTA")
#     print(f"Intento: {cantidad_intentos}")
#     if cantidad_intentos == 3:
#         break
#     clave = input("Reingrese su clave: ")
# else:#SOLO PYTHON
#     print("CONTRASEÑA CORRECTA")

# if cantidad_intentos == 3: 
#     print("AGOTO SUS INTENTOS")
# else:
#     print("BIENVENIDO AL SISTEMA")

#Ejemplo 2: Tengo que validar una nota entre 1 y 10

# nota = int(input("Ingrese la nota: (1-10) "))

# if nota >= 1 and nota <= 10:
#     print("NOTA CORRECTA")
# else:
#     print("NOTA INCORRECTA")

#Dos caminos
#1.Preguntar por el error
# while nota > 10 or nota < 1:
#     print("Nota incorrecta")
#     nota = int(input("Reingrese su nota: (1-10) "))

#2.Negar lo que esta bien
# while not (nota >= 1 and nota <= 10):
#     print("Nota incorrecta")
#     nota = int(input("Reingrese su nota: (1-10) "))
    
# print(f"Su nota es: {nota}")

#Ejemplo 3: Validar genero (m-f-nb)

# genero = input("Ingrese su genero: (m-f-nb) ")

# while genero != "m" and genero != "f" and genero != "nb":
#     print("ERROR GENERO INVALIDO")
#     genero = input("Reingrese su genero: (m-f-nb) ")
    
# print(f"Su genero es: {genero}")

#Ejemplo 4: Pedir un numero hasta que se ingrese el numero 5

# while True:
#     numero = int(input("Ingrese un numero: "))
#     print(numero)
    
#     if numero == 5:
#         break

#Pedir los datos de una persona

#Nombre (Que tenga al menos 3 caracteres)
# #Edad (Que sea entre 1 y 100 años)
# #Sexo (M - F)

# nombre = input("Ingrese su nombre: ")
# while len(nombre) < 3:
#     print("EL NOMBRE NO PUEDE TENER MENOS DE 3 CARACTERES")
#     nombre = input("Reingrese su nombre: ")

# edad = int(input("Ingrese su edad: (1-100) "))
# while edad > 100 or edad < 1:
#     print("EDAD NO VALIDA. DEBE SER ENTRE 1 y 100 AÑOS")
#     edad = int(input("Reingrese su edad: (1-100) "))

# sexo = input("Ingrese su sexo: (M-F) ")
# while sexo != "M" and sexo != "F":
#     print("SEXO INVALIDO (M o F)")
#     sexo = input("Reingrese su sexo: (M-F) ")

# print(f"{nombre} - {sexo} - {edad}")