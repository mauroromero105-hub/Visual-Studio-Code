
#División 115-2. Alumno: Romero, Mauro Eduardo

# Mostrar 10 repeticiones de números ascendentes desde el 1 al 10.

# contador = 0 
# numero_ascen = 0 

# while contador < 10:
#     numero_ascen += 1
#     print(numero_ascen)
#     contador += 1

# Mostrar 10 repeticiones de números descendentes desde el 10 al 1.


# contador = 0
# numero_descen = 11

# while contador < 10:
#     numero_descen -= 1
#     print(numero_descen)
#     contador += 1


# Mostrar la suma de los números desde el 1 hasta el 10.

# contador = 1
# suma = 0

# while contador <= 10:
#     suma += contador
#     contador += 1
#     print(suma)


# Mostrar la suma de los números pares desde el 1 hasta el 10.

# contador = 0 
# contador_pares = 0

# while contador <= 10:
#     if contador % 2 == 0:
#         contador_pares += contador

#     contador += 1

# print(f"La suma de los números pares dio el resultado: {contador_pares}")


# Solicitar el ingreso de 5 números, calcular la suma de los números ingresados y el promedio. Mostrar la suma y el promedio por pantalla.


# contador = 0
# suma = 0

# while contador < 5:
#     numero = int(input("Ingresar un número: "))
#     suma += numero
#     contador += 1

# promedio = suma / 5
# print(f"La suma de los números dio: {suma}")
# print(f"El promedio es: {promedio}")


# Solicitar al usuario que ingrese números (hasta que no quiera ingresar más). Calcular la suma de los números ingresados y el promedio de los mismos.


# contador = 0
# suma = 0
# cantidad = 0

# while contador < 1:
#     numero = int(input("Ingresar un numero: "))
#     suma += numero
#     cantidad += 1
    
#     pregunta = input("¿Quiere ingresar otro número? Si (S) o No (N): ")
#     if pregunta == "S":
#         contador = 0
#     elif pregunta == "N":
#         contador += 1

# promedio = suma / cantidad
# print(f"La suma de los números dio: {suma}")
# print(f"El promedio es de: {promedio:.2f}")


# Solicitar al usuario que ingrese números (hasta que no quiera ingresar más). Calcular la suma de los números positivos y el producto de los negativos.


# suma_positivos = 0
# prod_negativo =  -1

# while True:
#     numero = int(input("Ingresar un numero: "))
#     if numero > 0:
#         suma_positivos += numero
#     elif numero < 0: 
#         prod_negativo *= numero
#         prod_negativo = prod_negativo * -1
#     pregunta = input("¿Quiere ingresar otro número? Si (S) o No (N): ")
#     if pregunta == "N":
#         break
#     else:
#         True
# print(f"La suma de los numeros positivos dio: {suma_positivos}")
# print(f"El producto de los negativos son: {prod_negativo}")


# Ingresar 10 números enteros. Determinar el máximo y el mínimo.


# lista_numero = []

# while contador < 10:
#     numero = int(input("Colocar un número entero: "))
#     lista_numero.append(numero)
#     contador += 1

# minimo = min(lista_numero)
# maximo = max(lista_numero)

# print(f"El número maximo es: {maximo}")
# print(f"El número minimo es: {minimo}")

#                                                           NEXO

# Solicitar al usuario que ingrese como mínimo 5 números. Calcular la suma de los números ingresados y el promedio de los mismos.


# contador = 0
# suma = 0

# while contador < 5:
#     numero = float(input("Ingresar un numero: "))
#     suma += numero
#     contador += 1

# promedio = suma / 5
# print(f"La suma de los números dio: {suma}")
# print(f"El promedio es de: {promedio:.2f}")



# Solicitar al usuario que ingrese 5 números como mínimo y como máximo 10. Calcular la suma de los números ingresados y el promedio de los mismos.


# suma = 0
# cantidad = 0

# while True:
#     numero = int(input("Ingresar un número (5 números minimo y 10 como maximo): "))
#     suma += numero
#     cantidad += 1
#     if 4 < cantidad < 10:
#         pregunta = input("Quieres ingresar otro número. S(Si) N(No): ")
#         if pregunta == "N":
#             break
#     elif cantidad == 10:
#         break

# promedio = suma / cantidad
# print(f"La suma de los números dio: {suma}")
# print(f"El promedio es de: {promedio:.2f}")

#                                           INTEGRADOR WHILE

# Realizar un programa que permita que el usuario ingrese todos los números que desee. Una vez finalizada la carga determinar:
# La suma acumulada de los números negativos.
# La suma acumulada de los números positivos.
# La cantidad de números negativos ingresados.
# El promedio de los números positivos.
# El número positivo más grande.
# El porcentaje de números negativos ingresados, respecto del total de ingresos.

# suma_positivos = 0
# cant_positivos = 0
# suma_negativos =  0
# cant_negativos = 0
# numero_positivo = []

# while True:
#     numero = int(input("Ingresar un numero: "))
#     if numero > 0:
#         suma_positivos += numero
#         cant_positivos += 1
#         numero_positivo.append(numero)    
#     elif numero < 0: 
#         suma_negativos += numero
#         cant_negativos += 1
#     pregunta = input("¿Quiere ingresar otro número? Si (S) o No (N): ")
#     if pregunta == "N":
#         break
#     else:
#         True

# total_numeros = cant_positivos + cant_negativos
# promedio_positivos = suma_positivos / cant_positivos
# maximo_positivos = max(numero_positivo)
# porcentaje_negativos = (cant_negativos * 100) / total_numeros

# print(f"La suma de los numeros positivos dio: {suma_positivos}")
# print(f"El promedio de los numeros positivos es de: {promedio_positivos}")
# print(f"El número positivo maximo es: {maximo_positivos}")
# print(f"La suma de los negativos son: {suma_negativos}")
# print(f"La cantidad de numeros negativos son: {cant_negativos}")
# print(f"El porcentaje de numeros negativos es de: {porcentaje_negativos}%")