# conjunto = {3,5,9,5,3,4,3}
# print(conjunto)
# print(type(conjunto))

#DECLARAR UN CONJUNTO VACIO.

#Un conjunto lo declaro en llaves. Pero tambien las llaves me permiten declarar diccionarios.

# conjunto = {}#NO ME FUNCIONA
# conjunto = set()
# # conjunto = {3,5,9,5,3,4,3}
# print(type(conjunto))#dict
# print(conjunto)

#Los conjuntos son de tipo mutable (aunque no parezca a simple vista)

# conjunto = {3,5,9,5,3,4,3}

# print(f"Conjunto antes: {conjunto}")
# print(f"Id conjunto antes: {id(conjunto)}")

#conjunto[0] = 10 --> A simple vista parece inmutable ya que no puedo modificar sus elementos por un indice.

# conjunto.add(10)
# conjunto.remove(5)

#print(conjunto[0])

#El objeto set no es indexable (no posee indice)

# print(f"Conjunto despues: {conjunto}")
# print(f"Id conjunto despues: {id(conjunto)}")

#Por más que no sea indexable yo puedo recorrerlo en un for. Pero tiene que ser un foreach y no un for in range

# for elemento in conjunto:
#     print(elemento)

#¿Qué puedo hacer con los sets?

#1.Eliminar repeticiones

# lista_nombres = ["Mariano","Mariano","Mariano","Ana","Ana","Juan","Jose","Maria"]

# print(f"Lista antes: {lista_nombres}")
# conjunto = set(lista_nombres)
# lista_nombres = list(conjunto)
# print(f"Lista despues: {lista_nombres}")

#2.Operaciones de conjuntos matematicos

#Union

# conjunto_a = {1,2,3}
# conjunto_b = {3,4,5}
# conjunto_union = conjunto_a.union(conjunto_b)

# print(f"a = {conjunto_a}")
# print(f"b = {conjunto_b}")
# print(f"a U b = {conjunto_union}")

#Intercepcion

# conjunto_a = {1,2,3}
# conjunto_b = {3,4,5}
# conjunto_intercepcion = conjunto_a.intersection(conjunto_b)

# print(f"a = {conjunto_a}")
# print(f"b = {conjunto_b}")
# print(f"a intercepcion b = {conjunto_intercepcion}")

#Diferencia

# conjunto_a = {1,2,3}
# conjunto_b = {3,4,5}
# #a - b
# conjunto_resultado = conjunto_a - conjunto_b
# #b - a
# conjunto_resultado = conjunto_b - conjunto_a

# print(f"a = {conjunto_a}")
# print(f"b = {conjunto_b}")
# # print(f"a - b = {conjunto_resultado}")
# print(f"b - a = {conjunto_resultado}")

#3.Un par de metodos extra

#ADD --> Agrega un elemento al conjunto

# conjunto = {1,2,3}
# print(f"Antes del add : {conjunto}")
# print(f"id antes del add : {id(conjunto)}")
# conjunto.add(10)
# conjunto.add(3)#No hace nada
# print(f"Despues del add : {conjunto}")
# print(f"id despues del add : {id(conjunto)}")

#REMOVE --> Quita el elemento pasado por parametro, si este no existe rompe.

# conjunto = {1,2,3}
# print(f"Antes del remove: {conjunto}")

# try:
#     conjunto.remove(2)
#     conjunto.remove(10)#ERROR --> Tengo capturar excepciones para evitar que rompa
# except:
#     print("ERROR NO SE PUEDE ELIMINAR UN ELEMENTO QUE NO EXISTE.") 
    
# print(f"Despues del remove: {conjunto}")

#METODO DISCARD --> Igual al remove pero no rompe

# conjunto = {1,2,3}
# print(f"Antes del discard: {conjunto}")
# print(f"id antes del discard : {id(conjunto)}")
# conjunto.discard(2)
# conjunto.discard(10)#ERROR --> Tengo capturar excepciones para evitar que rompa
# print(f"Despues del discard: {conjunto}")
# print(f"id despues del discard : {id(conjunto)}")

#METODO POP --> Elimina el primer elemento del conjunto y lo devuelve

# conjunto = {1,3,4,5,9,10}
# print(f"Antes del pop: {conjunto}")
# elemento_eliminado = conjunto.pop()
# print(f"Despues del pop: {conjunto}")
# print(f"Elemento eliminado: {elemento_eliminado}")

# for elemento in range(len(conjunto)):
#     print(f"Antes del pop: {conjunto}")
#     elemento_eliminado = conjunto.pop()
#     print(f"Despues del pop: {conjunto}")
#     print(f"Elemento eliminado: {elemento_eliminado}")

#METODO CLEAR --> Limpia el conjunto, lo deja vacio

# conjunto = {1,2,3}

# print(f"Antes del clear: {conjunto}")
# conjunto.clear()
# print(f"Despues del clear: {conjunto}")

#METODO UPDATE --> Une cualquier iterable al conjunto

# conjunto = {1,2,3}
# lista_numeros = [2,4,5,7,9,2,7,9,4]

# print(f"Antes del update: {conjunto}")
# conjunto.update(lista_numeros)
# print(f"Despues del update: {conjunto}")