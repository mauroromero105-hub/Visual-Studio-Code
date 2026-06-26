import random

numero_random = random.randint(1,10)
print(numero_random)

#Estructuras simples (if) --> Hay solo una opcion para decidir

# if True:
#     print("Hola Mundo")

# if False:
#     print("Hola Mundo")

#Ejemplo --> Debemos decir la palabra "Hola" si el que ingreso al sistema es "Mariano"

# #1.Entradas
# nombre = input("Ingrese su nombre: ")

# #2.Procesos
# # if condicion:
# #     #codigo
# if nombre == "Mariano":
#     #3.Salidas
#     print("Hola")
    
#Estructuras dobles (if-else) (if-elif)

#Ejemplo --> Deberiamos decir la palabra "Hola" si el que ingreso al sistema es Mariano, sino debemos decir la palabra "Chau"

# #1.Entradas
# nombre = input("Ingrese su nombre: ")

#2.Procesos (solucionar el problema)


#MAL (ESTOY USANDO DOS ESTRUCTURAS SIMPLES)
# if nombre == "Mariano":
#     #3.Salida 1
#     print("Hola")
    
# if nombre != "Mariano":
#     #3.Salida 2
#     print("Chau")

# if nombre == "Mariano":
#     #3.Salida 1
#     print("Hola")
# else:
#     #3.Salida 2
#     print("Chau")


#Ejemplo 2 --> Deberiamos decir la palabra "Hola" si el que ingreso al sistema es Mariano, si ingreso "Jose" decimos "Chau"

#1.Entradas
# nombre = input("Ingrese su nombre: ")

#MAL (ESTOY USANDO DOS ESTRUCTURAS SIMPLES)
# if nombre == "Mariano":
#     #3.Salida 1
#     print("Hola")
    
# if nombre == "Jose":
#     #3.Salida 2
#     print("Chau")

# if nombre == "Mariano":
#     #3.Salida 1
#     print("Hola")
# elif nombre == "Jose":
#     #3.Salida 2
#     print("Chau")


#Estructura multiple (if-elif-else) 

#Ejemplo:
#Debemos decir "Sos adulto" si la persona tiene 18 o más años
#Debemos decir "Sos adolescente" si la persona tiene entre 13 y 17 años
#Debemos decir "Sos niño" si la persona es menor a 13 años

#1.Entradas
edad = int(input("Ingrese su edad: "))

#2.Procesos

if edad >= 18:
    print("Es adulto")
elif edad >= 13 and edad <= 17:
    print("Es adolescente")
else:
    print("Sos niño")