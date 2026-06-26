#La estructura for me permite repetir mi codigo pero a diferencia del while solo lo voy a usar cuando sepa la cantidad de veces que se repita mi algoritmo (pedir 5 numeros, pedir 10 numeros, etc) o sea cuando este aclarada la cantidad de veces que tenga que repetir ese codigo.
#No voy a poder usar el for, para repetir un algoritmo que no sepa cuantas veces se va a repetir (Pedir un numero hasta que el usuario quiera).
#A diferencia del while en PYTHON el for no genera un bucle infinito, ya que el for de python no evalua una condición, simplemente recorrer un iterable (conjunto de datos, un string, un archivo, una lista, una tupla, un diccionario y un rango).

#lista_numeros = list(range(5))

# lista_numeros = range(inicio,fin,incremento)
#inicio = incluyente (lo incluye en la secuencia)
#fin = excluyente (no lo incluye en la secuencia)
#incremento (puede ser tambien decremento)
# lista_numeros = list(range(0,10,1))
# print(lista_numeros) 

#Pedir un numero 3 veces y mostrarlo

#WHILE

# contador = 0

# while contador < 3:
#     numero = int(input("Ingrese un numero: "))
#     print(numero)
#     contador += 1

#FOR

# lista_numeros = [5,1,44]

# for i in range(3):
#     numero = int(input("Ingrese un numero: "))
#     print(numero)

# for i in lista_numeros:
#     numero = int(input("Ingrese un numero: "))
#     print(numero)

# for i in "123":
#     numero = int(input("Ingrese un numero: "))
#     print(numero)

# for numero in range(5):
#     print(numero)

# print("FIN")

# for numero in range(5,-1,-1):
#     print(numero)

# print("FIN")

#BREAK

# for numero in range(5):
#     print(numero)
#     if numero == 2:
#         break

#CONTINUE 

# for numero in range(5):
#     if numero == 2:
#         continue
#     print(numero)

# Dar 100 vueltas en el for y evitar los numeros pares

for numero in range(100):
    if numero % 2 == 0:
        continue

    print(f"ES IMPAR : {numero}")

#FOR ANIDADO 

# for i in range(3):
#     for j in range(2):
#         print(f"i = {i} - j = {j}")