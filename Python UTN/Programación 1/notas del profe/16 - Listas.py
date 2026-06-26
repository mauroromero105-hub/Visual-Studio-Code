#APPEND --> Me permite agregar un elemento al final de la lista

# lista_nombres = ["Mariano","Ana","Juan"]
# # lista_nombres = []
# # lista_nombres = list()

# print(f"Antes del append: {lista_nombres}")

# lista_nombres.append("Maria")
# lista_nombres.append(50)
# lista_nombres.append(True)

# print(f"Despues del append: {lista_nombres}")

#INSERT --> Me permite insertar un elemento en la posición que yo quiera


# lista_nombres = ["Mariano","Ana","Juan"]

# print(f"Antes del insert: {lista_nombres}")
# lista_nombres.insert(0,"Maria")#Agrego a Maria en el primer elemento
# #lista_nombres.insert(1,"Maria")#Agrego a Maria en el segundo elemento
# #lista_nombres.insert(2,"Maria")#Agrego a Maria en el tercer elemento
# #lista_nombres.insert(999999999,"Maria")#Si ponen un indice fuera de rango lo agrega solito al final (replica al append)
# # lista_nombres.insert(-1,"Maria")#Agrego a Maria en el anteúltimo elemento
# # lista_nombres.insert(3,"Maria")#Agrego a Maria al final de la lista
# print(f"Despues del insert: {lista_nombres}")

# #El insert me sirve para agregar un elemento ya sea al principio de la lista o en el medio, pero si lo quiero usar para agregar uno al final para eso uso el append.

#EXTEND --> Une una lista con otra.

# lista_a = ["Mariano","Juan","Jose"] 
# lista_b = ["Ana","Maria","Juliana"]

# print("ANTES DEL EXTEND:")
# print(f"Lista a: {lista_a}")
# print(f"Lista b: {lista_b}")

# # lista_a.extend(lista_b)
# # lista_b.extend(lista_a)

# lista_a.extend(lista_a)

# print("DESPUES DEL EXTEND:")
# print(f"Lista a: {lista_a}")
# print(f"Lista b: {lista_b}")

# import random

# cartas = []
# cartas_normales = ["1","2","3","4","5","6","7","8","9","10","11","12"] * 4
# cartas_comodines = ["Fuego","Agua","Tierra","Aire"] * 2

# cartas.extend(cartas_normales)
# cartas.extend(cartas_comodines)

# random.shuffle(cartas)

# print(cartas)

#REMOVE --> Elimina la primer ocurrencia de un elemento especifico en la lista.

# lista_nombres = ["Mariano","Ana","Juan","Mariano"]

# print(f"Antes del remove: {lista_nombres}")
# lista_nombres.remove("Ana")
# lista_nombres.remove("Mariano")
# lista_nombres.remove("Jose")
# print(f"Despues del remove: {lista_nombres}")

# try:
#     #Todo el codigo que hace la operacion
#     print(lista_nombres)
#     dato_eliminar = input("Ingrese el dato a eliminar: ")
#     lista_nombres.remove(dato_eliminar)
#     print("ELIMINADO CON EXITO!")
# except:
#     print("EL DATO A ELIMINAR NO EXISTE!")
    
# print("EL PROGRAMA SIGUE EN CURSO")
# print(lista_nombres)

# try:
#     raise Exception("HOLA MUNDO")
#     division = 10 / 2
#     lista = []
#     print(lista[0])
# except ZeroDivisionError:
#     print("NO SE PUEDE DIVIDIR POR CERO")
# except IndexError:
#     print("Indice fuera de rango")
# except:
#     print("HUBO UN ERROR")

#POP --> Elimina un elemento en un indice especificado y lo devuelve. Si no se especifica borra el ultimo.

#1.Borrar un elemento especifico
# lista_nombres = ["Mariano","Ana","Juan","Mariano"]

# print(f"Antes del pop: {lista_nombres}")
#lista_nombres.pop(0)#Borro el primer elemento
#lista_nombres.pop(1)#Borro el segundo elemento
# lista_nombres.pop(2)#Borro el tercer elemento
# lista_nombres.pop(3)#Borro el último elemento
# lista_nombres.pop(-1)#Borro el último elemento
# lista_nombres.pop()#Borro el último elemento
# lista_nombres.pop(9999)#Borro el último elemento


#2.Borrar el último elemento (anti-append)

# lista_nombres.pop()#Borro el último elemento
# print(f"Despues del pop: {lista_nombres}")
    
# print(lista_nombres)

#CLEAR --> Elimina todos los elementos de la lista.

# lista_nombres = ["Mariano","Ana","Juan","Mariano"]

# print(f"Antes del clear: {lista_nombres}")
# lista_nombres.clear()
# print(f"Despues del clear: {lista_nombres}")

#INDEX --> Devuelve la posición de la primer ocurrencia del elemento a buscar

# lista_nombres = ["Mariano","Ana","Juan","Mariano"]

# try:
#     # indice = lista_nombres.index("Mariano")#0
#     # indice = lista_nombres.index("Ana")#1
#     # indice = lista_nombres.index("Maria")#ERROR
#     # indice = lista_nombres.index("Mariano",1)#3
#     #El start es incluyente
#     #El stop es excluyente
#     indice = lista_nombres.index("Mariano",1,4)
    
#     print(f"Indice: {indice} - Dato: {lista_nombres[indice]}")
# except:
#     print("ERROR. Persona no encontrada")

#Ejercicio:Eliminar un nombre de una lista 

# lista_nombres = ["Mariano","Ana","Juan","Mariano"]

# #Me sirve para busquedas simples en donde se busca un solo dato y se elimina un solo dato.
# try:
#     print(lista_nombres)
#     nombre_persona = input("Ingrese el nombre: ")
#     indice = lista_nombres.index(nombre_persona)
#     elemento = lista_nombres.pop(indice)
#     respuesta = input(f"Esta eliminado a {elemento} ¿Esta seguro?: (si/no) ")
    
#     if respuesta == "no":
#         lista_nombres.insert(indice,elemento)
#     else:
#         print(f"Usted elimino a {elemento} con exito: ")
# except ValueError:
#     print("El nombre no se encuentra en la lista!")
    
# print(lista_nombres)

# lista_numeros = [2,4,1,9,5]
# print(f"Antes del sort: {lista_numeros}")
# # lista_numeros.sort()#MENOR A MAYOR
# # lista_numeros.sort(reverse=True)#MAYOR A MENOR
# print(f"Despues del sort: {lista_numeros}")

# lista_nombres = ["Mariano","Ana","Juan","Mariano"]

# print(f"Antes del sort: {lista_nombres}")
# # lista_nombres.sort()#A-Z
# # lista_nombres.sort(reverse=True)#Z-A
# print(f"Despues del sort: {lista_nombres}")

#REVERSE --> El metodo me permite ordenar al reves la lista.

# lista_nombres = ["Mariano","Ana","Juan","Maria"]
# print(f"Antes del reverse: {lista_nombres}")
# lista_nombres.reverse()
# print(f"Despues del reverse: {lista_nombres}")

#SHUFFLE --> Funcion que me permite ordenar aleatoriamente la lista.

# import random

# lista_nombres = ["Mariano","Ana","Juan","Maria"]
# print(f"Antes del shuffle: {lista_nombres}")
# random.shuffle(lista_nombres)
# print(f"Despues del shuffle: {lista_nombres}")

#del --> Es una reservada que me permite eliminar el objeto que yo quiera.

lista_nombres = ["Mariano","Ana","Juan","Maria"]
print(f"Antes del del : {lista_nombres}")
# del lista_nombres[0]#Elimina el primer elemento --> si hacen algo asi en un lenguaje como C desarman toda la lista
#del lista_nombres[5]#Rompe
# del lista_nombres[1]#Eliminar el segundo elemento
# del lista_nombres[0]
# del lista_nombres
# del lista_nombres[1:3]
# print(f"Despues del del : {lista_nombres}")
