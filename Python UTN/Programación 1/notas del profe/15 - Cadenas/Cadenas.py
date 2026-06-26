from Funciones import *

# #cadena = "Hola Mundo" #Comillas dobles
# #cadena = 'Hola Mundo' #Comillas simples

# #Quiero que Hola Mundo se separe en comillas dobles dentro del texto
# #"Hola Mundo"

# # cadena = '"Hola Mundo"'

# #Quiero que Hola Mundo se separe en comillas simples dentro del texto
# #'Hola Mundo'

# # cadena = "'Hola Mundo'"

# #Quiero que Hola Mundo se separe en comillas simples dentro del texto
# # 'Hola' "Mundo"

# #Secuencia de escape --> un caracter especial que me permite realizar algo --> Por ejemplo \n
# #\n --> Salto de linea
# #\t --> Tabulación
# #\a --> Un sonido
# #\" --> Que esa comilla es parte de la cadena
# #\' --> Que esa comilla es parte de la cadena

# cadena = "'Hola' \"Mundo\""
# print(cadena)

# #Operaciones basicas

# #a) Indexación --> Al igual que en los arrays en las cadenas yo puedo acceder a un indice, cada elemento que acceda representara a un caracter.

# # cadena = "Hola"
# # cantidad_caracteres = len(cadena)
# # print(f"Esta cadena tiene {cantidad_caracteres} caracteres")

# # #Quiero acceder al primer caracter
# # print(f"{cadena[0]}")
# # #Quiero acceder al segundo caracter
# # print(f"{cadena[1]}")
# # #Quiero acceder al tercer caracter
# # print(f"{cadena[2]}")
# # #Quiero acceder al último caracter
# # print(f"{cadena[3]}")
# # print(f"{cadena[-1]}")#SOLO PYTHON
# # print(f"{cadena[cantidad_caracteres - 1]}")

# # #ERROR
# # print(f"{cadena[4]}")

# #b. Slincing (subcadena) --> Solo funciona en python

# cadena = "Hola Mundo Division 115"
# #cadena_dos = cadena[incio:fin]
# #inicio --> Es un indice incluyente
# #fin --> Es un indice excluyente

# #Quiero dos cadenas
# #Una que diga "Hola"
# #Otra que diga "Mundo"

# # cadena_dos = cadena[0:4]#Hola
# # print(cadena_dos)

# #cadena_tres = cadena[5:10] #Mundo
# #cadena_tres = cadena[5:] #Mundo Division 115
# #print(cadena_tres)

# #Borrar el ultimo caracter de la cadena

# # cadena = "Mariano"
# # # print(cadena[0:6])
# # print(cadena[0:-1])#Borra el último caracter de la cadena

# #El slincing no rompe

# # cadena = "Hola Mundo"
# # print(cadena[0:300])

# #3.Función len --> Me permite saber la cantidad de caracteres de la cadena (ojo, caracteres no son letras)

# # cadena = "Hola Mundo"
# # cantidad_caracteres = len(cadena)
# # print(f"Esta cadena tiene {cantidad_caracteres} caracteres")

# #4.Concatenación --> Unir una cadena con otra

# # cadena_uno = "Hola"
# # cadena_dos = "Mundo"

# # cadena_tres = cadena_uno + cadena_dos

# # print(f"Cadena uno = {cadena_uno}")
# # print(f"Cadena dos = {cadena_dos}")
# # print(f"Cadena tres = {cadena_tres}")

# # cadena = "Hola"
# # print(f"CADENA ANTES: {cadena}")

# # cadena += "Mundo"
# # print(f"CADENA DESPUES: {cadena}")

# #5.Repetición (SOLO FUNCIONA EN PYTHON)

# # cadena = "Hola"
# # cadena_dos = cadena * 5 #Me la repite 5 veces
# # # cadena_dos = cadena * 1 #La deja igual
# # # cadena_dos = cadena * 0 #La deja vacia
# # # cadena_dos = cadena * -2 #La deja vacia
# # # cadena_dos = cadena * 2.5#ROMPE

# # print(f"cadena original: {cadena}")
# # print(f"cadena repetida: {cadena_dos}")

# #6.Operadores relacionales

# # ==
# # print("Mariano" == "Jose") #FALSE
# # print("Mariano" == "Mariano") #TRUE
# # print("Mariano" == "mariano") #FALSE
# # print("M" == "m") #77 == 109 #FALSE

# #Si nosotros llegaramos a hacer esto en C rompe 

# #!=
# # print("Mariano" != "Jose") #TRUE
# # print("Mariano" != "Mariano") #FALSE
# # print("Mariano" != "mariano") #TRUE
# # print("M" != "m") #77 != 109 #TRUE

# # Mayor/Mayor igual (en el menor sucede lo mismo)

# # print("M" > "m")# 77 > 109 --> FALSE
# # #M --> 77
# # #m --> 109
# # print("m" > "M")# 109 > 77 --> TRUE 

# # print("Ana" > "Jose") #FALSE
# # #print("Jose" > "Ana") 

# # print("Mariano" > "Mariana")#TRUE. El ultimo caracter definio la cadena más grande 'o' > 'a' (111 > 97)
# # print("Mariano" >= "Mariano")#TRUE

# # print("Ana" > "Mariano") #False
# # print("Zoe" > "Mariano")#True

# # print("~" > "z")
# # print("Zoe" > "ana") #90 > 97 --> FALSE
# # print("ana" > "Zoe") #97 > 90 --> TRUE

# #7.Recorrer cadenas

# #a)Mostrar letra por letra de la cadena

# # cadena = "Mariano"

# # #for in range #(VAMOS A USAR ESTA)
# # for i in range(len(cadena)):
# #     print(f"{cadena[i]}")

# #foreach
# # for caracter in cadena:
# #     print(caracter)

# #b)Mostrar la cadena sin la letra 'a'

cadena = "Mariano"
for i in range(len(cadena)):
    if cadena[i] != 'a':
        print(cadena[i],end="")
        
print("")

# #c)Contar la cantidad de 'a' que hay en mi cadena

# cadena = "amenaza"
# contador = contar_letra(cadena,'a')

# # for i in range(len(cadena)):
# #     if cadena[i] == 'a':
# #         contador += 1
        
# print(f"En la cadena hay {contador} de letra 'a'")

# #MODIFICAR CADENAS
# #Una cadena es un objeto de tipo inmutable por lo que no puede ser modificado una vez definido. Pero si puede ser reasignado (puedo pisar el valor anterior por uno nuevo)

# # cadena = "Hola mundo"
# # # cadena_dos = "Hola mundo"
# # # cadena_tres = "Hola mundo"
# # print(id(cadena))
# # cadena = "Chau Mundo"
# # print(id(cadena))

# # cadena = "Hola"
# # print(f"Valor: {cadena} | id: {id(cadena)}")
# # cadena += "p"#Cuando concateno no estoy modificando la cadena original, simplemente le estoy pisando el valor por uno nuevo
# # # cadena = cadena + "p"
# # print(f"Valor: {cadena} | id: {id(cadena)}")

# # array = [1,3,5]
# # print("ANTES:")
# # print(id(array))
# # array[0] = 10
# # print("DESPUES:")
# # print(id(array))

# # print(id(cadena_dos))
# # print(id(cadena_dos))

# #Quiero modificar el primer caracter por una A (NO PUDE)

# #cadena = "Hola mundo"
# # print(f"Valor: {cadena} | id: {id(cadena)}")

# # #cadena[0] = "A"#NO PUEDO, ya que al ser un objeto inmutable, no puedo cambiar su contenido una vez definido.
# # #Pero si puedo reasignarle o pisarle el valor a esa cadena
# # cadena = "Chau"
# # print(f"Valor: {cadena} | id: {id(cadena)}")


#a)Quiero modificar el primer caracter por una A

# cadena = "Hola mundo"
# cadena_nueva = ""

# print(f"Variable cadena Valor: {cadena} | id: {id(cadena)}")

# for i in range(len(cadena)):
#     if i == 0:
#         cadena_nueva += "A"
#     else:
#         cadena_nueva += cadena[i]
        
# print(f"Variable cadena_nueva Valor: {cadena_nueva} | id: {id(cadena_nueva)}")


# #a)Quiero modificar el tercer caracter por una X

# # cadena = "Mariano"
# # #cadena[2] = "X"

# # print(f"CADENA ANTES: {cadena} | {id(cadena)}")
# # cadena = modificar_elemento_cadena(cadena,2,"X")
# # print(f"CADENA DESPUES: {cadena} | {id(cadena)}")

# #b)Reemplazar cada letra 'a' por una 'z'

# cadena = "Mariano"
# cadena_copia = ""

# for i in range(len(cadena)):
#     if cadena[i] == "a":
#         cadena_copia += "z"
#     else:
#         cadena_copia += cadena[i]

# print(f"Cadena final: {cadena_copia}")

# cadena_copia = reemplazar_cadena(cadena,"a","z")

# print(f"Cadena original: {cadena} | {id(cadena)}")
# print(f"Cadena copiada: {cadena_copia} | {id(cadena_copia)}")