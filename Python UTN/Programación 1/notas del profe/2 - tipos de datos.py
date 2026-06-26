#Operadores aritmeticos

#sumar-restar-dividir-multiplicar-calcular_resto-calcular_potencia

#Sumar (+)
# resultado = 10 + 5
# print(resultado)

#Restar (-)
# resultado = 10 - 5
# print(resultado)

# #División (/) --> Siempre cuando dividan me va a dar un numero float, al dividir por cero da error.

# resultado = 10 / 5
# #resultado = 10 / 0

# print(resultado)

#División entera (//) --> Siempre cuando dividan con este operador va a dar un resultado entero (redondeando para abajo), al dividir por cero da error.

# resultado = 9 // 5
# resultado = 10 // 0

# print(resultado)

#Multiplicar (*)
# resultado = 10 * 5
# print(resultado)

#Potencia (**) --> Me permite calcular la potencia de un numero

#resultado = 2 ** 2
#resultado = 2 ** 3
#resultado = 2 ** 5

#print(resultado)

#Resto (%) --> Me permite calcular el resto de una división entera, es util para el calculo de un numero par, al dividir por cero da error.

# resultado = 5 % 2
# print(resultado)

# resultado = 6 % 2
# print(resultado)

# resultado = 9 % 5
# print(resultado)

# resultado = 10 % 0
# print(resultado)

#OPERADORES RELACIONALES

#Mayor (>) --> Me permite verificar la mayoria de un numero (Si el numero de la IZQUIERDA es MAYOR al de la DERECHA me va a dar como resultado TRUE caso contrario devuelve FALSE)

# print(10 > 5)#True
# print(5 > 10)#False
# print(10 > 10)#False

#Menor (<) --> Me permite verificar si un numero es menor a otro (si el numero de la IZQUIERDA es MENOR al de la DERECHA me va a dar un resultado TRUE, caso contrario devuelve FALSE)

# print(10 < 5) # 10 es menor a 5 --> False
# print(5 < 10) # 5 es menor a 10 --> True
# print(10 < 10) # 10 es menor a 10 --> False

#Mayor/Igual (>=) --> Me permite verificar si un numero es mayor o igual a otro (Si el numero de la IZQUIERDA es MAYOR o IGUAL al de la DERECHA me va a dar como resultado TRUE caso contrario devuelve FALSE)

# print(10 >= 5) # 10 es mayor o igual a 5 --> True
# print(5 >= 10) # 5 es mayor o igual a 10 --> False
# print(10 >= 10)# 10 es mayor o igual a 10 --> True

#Menor/Igual (<=) --> Me permite verificar si un numero es menor o igual a otro (Si el numero de la IZQUIERDA es MENOR o IGUAL al de la DERECHA me va a dar como resultado TRUE caso contrario devuelve FALSE)

# print(10 <= 5) # 10 es menor o igual a 5 --> False
# print(5 <= 10) # 5 es menor o igual a 10 --> True
# print(10 <= 10)# 10 es menor o igual a 10 --> True

#Igualdad (==) --> Me permite verificar si el dato de la izquierda es IGUAL al dato de la derecha, en caso de que sean IGUALES devuelve TRUE, y si son distintos devuelve FALSE

# print(5 == 5) #True
# print(10 == 5) #False
# print("Mariano" == "Jose")#False
# print("Mariano" == "Mariano")#True

#Distinto (!=) --> Me permite verificar si el dato de la izquierda es DISTINTO al dato de la derecha, en caso de que sean DISTINTOS devuelve TRUE, y si son iguales devuelve FALSE

# print(5 != 5) #False
# print(10 != 5) #True
# print("Mariano" != "Jose")#True
# print("Mariano" != "Mariano")#False

#OPERADORES LOGICOS --> Se usan para tomar decisiones.

#and --> Me inidca que se tienen que cumplir las dos condiciones para que el resultado final sea TRUE, normalmente los usamos cuando se tienen que cumplir todos los casos

# print(True and True) #True
# print(True and False) #False
# print(False and True) #False
# print(False and False) #False

#or --> Me inidca que se tiene que cumplir al menos una de las condiciones para que el resultado final sea true.

# print(True or True) #True
# print(True or False) #True
# print(False or True) #True
# print(False or False) #False

#not --> Negar la condicion actual

# print(not True) #False
# print(not False) #True

# print(not ("Mariano" == "Mariano"))
# print(not ("Mariano" != "Mariano"))
#OPERADORES LOGICOS --> Se usan para tomar decisiones.

#and --> Me inidca que se tienen que cumplir las dos condiciones para que el resultado final sea TRUE, normalmente los usamos cuando se tienen que cumplir todos los casos

# print(True and True) #True
# print(True and False) #False
# print(False and True) #False
# print(False and False) #False

#or --> Me inidca que se tiene que cumplir al menos una de las condiciones para que el resultado final sea true.

# print(True or True) #True
# print(True or False) #True
# print(False or True) #True
# print(False or False) #False

#not --> Negar la condicion actual

# print(not True) #False
# print(not False) #True

# print(not ("Mariano" == "Mariano"))
# print(not ("Mariano" != "Mariano"))

#Operadores de asignación

#numero = 10
#Agregarle más numeros (+=)
 
# print(f"Numero antes: {numero}")
# #numero += 5
# #numero += 1
# print(f"Numero despues: {numero}")

#Decrementar numeros (-=)

# print(f"Numero antes: {numero}")
# numero -= 5
# print(f"Numero despues: {numero}")

# print(f"Numero antes: {numero}")
# numero *= 5
# print(f"Numero despues: {numero}")

# print(f"Numero antes: {numero}")
# numero /= 5
# print(f"Numero despues: {numero}")

# print(f"Numero antes: {numero}")
# numero %= 5
# print(f"Numero despues: {numero}")


#CASTING--> Pasar de un tipo de dato a otro

#1.Primer caso --> Puedo convertir un número flotante a un string o a un entero

# numero_flotante = 3.999999
# numero_entero = int(numero_flotante)#Redondea para abajo
# numero_string = str(numero_flotante)

# #Creamos un objeto type() que me permite verificar de que tipo de dato (objeto) es mi variable.

# print(f"{numero_flotante} - {type(numero_flotante)}")
# print(f"{numero_entero} - {type(numero_entero)}")
# print(f"{numero_string} - {type(numero_string)}")

#2.Segundo caso --> Puedo convertir un número entero a un string o a un flotante

# numero_entero = 10
# numero_flotante = float(numero_entero)
# numero_string = str(numero_entero)

# print(f"{numero_entero} - {type(numero_entero)}")
# print(f"{numero_flotante} - {type(numero_flotante)}")
# print(f"{numero_string} - {type(numero_string)}")


#3.Tercer caso --> Puedo convertir un número string a un entero o a un flotante

# numero_string = '10'
# # numero_string = '10M'
# # numero_string = "3.14"
# numero_entero = int(numero_string)
# numero_flotante = float(numero_string)

# print(f"{numero_string} - {type(numero_string)}")
# print(f"{numero_entero} - {type(numero_entero)}")
# print(f"{numero_flotante} - {type(numero_flotante)}")
