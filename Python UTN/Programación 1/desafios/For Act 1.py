# Mostrar los números ascendentes desde el 1 al 10

# for numero in range(1,11,1):
#     print(numero)

# Mostrar los números descendentes desde el 10 al 1

# for numero in range(10,0,-1):
#     print(numero)

# Ingresar un número. Mostrar los números desde 0 hasta el número ingresado.

# numero = int(input("Ingresar un numero:"))
# for i in range(0,numero + 1):
#     print(i)

# Ingresar un número y mostrar la tabla de multiplicar de ese número. Por ejemplo si se ingresa el numero 5:

# numero = int(input("Ingresar un número: "))

# for j in range(1, 11):
#     resultado = numero * j
#     print(f"{numero} * {j} = {resultado}")

# Se ingresan un máximo de 10 números o hasta que el usuario ingrese el número 0. Mostrar la suma y el promedio de todos los números.

# suma = 0
# contador = 0

# for i in range(10):
#     numero = int(input("Ingresar un número: "))
#     contador += 1
#     if numero == 0:
#         break
#     suma += numero
#     promedio = suma / contador
# print(f"La suma de los numeros son: {suma}\nEl promedio de los numeros es: {promedio}")

# Imprimir los números múltiplos de 3 entre el 1 y el 10.

# for i in range(1,11):
#     if i % 3 != 0:
#         continue

#     print(f"Los numeros multiplos por 3 son: {i}")

# Mostrar los números pares que hay desde la unidad hasta el número 50.

# for i in range(51):
#     if i % 2 != 0:
#         continue
    
#     print(f"Los numeros pares son: {i}")

# Realizar un programa que permita mostrar una pirámide de números. Por ejemplo: si se ingresa el numero 5, la salida del programa será la siguiente:

# numero = int(input("Ingresar numero: "))

# for i in range(1, numero + 1):
#     for j in range (1, i + 1):
#         print(j, end='')
#     print()

# Ingresar un número. Mostrar todos los divisores que hay desde el 1 hasta el número ingresado. Mostrar la cantidad de divisores encontrados.

# numero = int(input("Ingresar numero: "))
# contador = 0

# print(f"Los divisores de {numero} son: ")
# for i in range(1, numero + 1):
#     if numero % i == 0:
#         contador += 1
#         print(i)
# print(f"La cantidad de divisores que hay son: {contador}")


# Ingresar un número. Determinar si el número es primo o no.

# numero = int(input("Ingresar numero: "))
# contador = 0

# for i in range(1, numero + 1):
#     if numero % i == 0:
#         contador += 1
# if contador == 2:
#     print(f"El numero {numero} es primo")
# else:
#     print(f"El numero {numero} no es primo")

# Ingresar un número. Mostrar cada número primo que hay entre el 1 y el número ingresado. Informar cuántos números primos se encontraron.

# numero = int(input("Ingresar numero: "))
# cant_primo = 0

# print(f"Numeros primos entre 1 y {numero} son:")
# for i in range(2, numero + 1):
#     contador = 0
#     for j in range(1, i + 1):
#         if i % j == 0:
#             contador += 1
#     if contador == 2:
#         cant_primo += 1
#         print(i)
# print(f"La cantidad de numeros primos que hay son: {cant_primo}")