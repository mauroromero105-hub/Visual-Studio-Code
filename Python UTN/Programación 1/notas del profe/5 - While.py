#El while es similar a un if (en su estructura) con la diferencia de que el código se va a repetir de manera constante mientras esa condición sea verdadera

# while True:
#     print("Hola Mundo")

# while False:
#     print("Hola Mundo")

#Ejemplo 1 --> Contar la cantidad de vueltas que deberia hacer el while 
#Quiero que el while haga 5 vueltas

# contador = 0

# while contador < 5:
#     print("Hola")
#     print(contador)
#     contador += 1

#Pedir 5 numeros y mostrarlos

# contador = 0

# while contador < 5:
#     numero = int(input("Ingrese un numero: "))
#     print(numero)
#     contador += 1

#Pedir 5 numeros y contar solo los numeros pares

# contador = 0 #Vueltas del while
# contador_pares = 0

# while contador < 5:
#     numero = int(input("Ingrese un numero: "))
    
#     if numero % 2 == 0:
#         contador_pares += 1
        
#     contador += 1
    
# print(f"La cantidad de pares es de: {contador_pares}")

#Un acumulador es similar a un contador, con la diferencia de que en vez de incrementarse con una cantidad fija, va a ser una cantidad variable. Voy a tener que usar una variable para incrementar ese acumulador.

#Pedir 5 numeros y mostrar la suma de los mismos

#1-2-3-4-5 --> 15

# contador = 0 #Contar las vueltas del while
# acumulador = 0 

# while contador < 5:
#     numero = int(input("Ingrese un numero: "))
#     acumulador += numero
#     contador += 1

#Pedir 5 numeros y calcular el porcentaje de los positivos

#1.Primero tengo que saber cuantos numeros positivos tengo
#2.Recien ahi puedo calcular el porcentaje

# contador = 0 #Vueltas del while
# contador_positivos = 0

# while contador < 5:
#     numero = int(input("Ingrese un numero: "))
    
#     if numero > 0:
#         print("POSITIVO")
#         contador_positivos += 1
    
#     contador += 1

# porcentaje_positivos = (contador_positivos * 100) / contador
    
# print(f"Hay un total de {contador_positivos} positivos.")
# print(f"El porcentaje de positivos es de {porcentaje_positivos} %")

#Ejemplo 1: Pedir 5 numeros y calcular el promedio de los mismos.
#Es un promedio no condicionado

# acumulador = 0
# contador = 0

# while contador < 5:
#     numero = int(input("Ingrese un numero: "))
#     acumulador += numero
#     contador += 1
#     #MAL --> Va a calcular el promedio 5 veces
#     #promedio = acumulador / contador
    
# #FUERA DEL WHILE 
# promedio = acumulador / contador
    
# print(f"La suma de los numeros es: {acumulador}")
# print(f"La cantidad de numeros es: {contador}")
# print(f"El promedio es: {promedio}")

#Ejemplo 2: Pedir 5 numeros y calcular el promedio de los positivos.
#Promedio condicionado --> Significa que puede que no ocurra (Que no haya positivos)

# contador = 0 #Cantidad de vueltas del while
# contador_positivos = 0 #Cantidad de positivos
# acumulador_positivos = 0 #Suma de solo los positivos

# while contador < 5:
#     numero = int(input("Ingrese un numero: "))
    
#     if numero > 0:
#         contador_positivos += 1
#         acumulador_positivos += numero
    
#     contador += 1

    
# print(f"Cantidad positivos = {contador_positivos}")
# print(f"Suma de positivos = {acumulador_positivos}")

# #BIEN
# #Si al menos hay un positivo
# if contador_positivos > 0:
#     promedio_positivos = acumulador_positivos / contador_positivos
#     print(f"Promedio positivos: {promedio_positivos}")
# else:
#     print("No es posible calcular el promedio ya que no se ingreso ningun positivo.")

#MAL (Se tiene que dividir por la cantidad de positivos que tengo no la cantidad de numeros total)
# promedio_positivos = acumulador_positivos / contador

#MAXIMOS Y MINIMOS

#Pedimos 3 numeros y tenemos que calcular su maximo y su minimo

# contador = 0 #Cantidad de vueltas del while

#Bandera --> Es como un checkpoint o punto de control que nuestro sistema hace y activa alguna función (UNA SOLA VEZ), es una acción que ocurre en mi sistema una sola vez y que lo desencadena una determinada acción

#En nuestro caso necesitamos que el sistema le de un valor por defecto al maximo y al minimo solamente la PRIMERA VEZ que se pide un numero

# # bandera = "desactivada"
# bandera = False

# while contador < 3:
#     #Necesito capturar el momento en el que el usuario ingreso el primer número    
#     numero = int(input("Ingrese un numero: "))

#     # if bandera == "desactivada":
#     if bandera == False:
#         print("PUNTO DE CONTROL : Se pidio un numero por primera vez")
#         maximo_numero = numero 
#         minimo_numero = numero
#         #bandera = "activada"
#         bandera = True
#     else:
#         #El algoritmo que me permita calcular el maximo/minimo
#         if numero > maximo_numero:
#             maximo_numero = numero
#         elif numero < minimo_numero:
#             minimo_numero = numero
    
#     contador += 1
    
# print(f"Numero maximo: {maximo_numero}")
# print(f"Numero minimo: {minimo_numero}")

#Ingresar numeros hasta que el usuario quiera

#Ejemplo: Pedir numeros hasta que el usuario quiera y mostrarlos

#Con break

# while True:
#     numero = int(input("Ingrese un numero: "))
#     print(numero)
    
#     continuar = input("¿Quiere continuar? (si/no) ")
#     if continuar == "no":
#         break
    
#Sin break

# continuar = "si"

# while continuar != "no":
#     numero = int(input("Ingrese un numero: "))
#     print(numero)
    
#     continuar = input("¿Quiere continuar? (si/no) ")