#Un arreglo es una estructura de datos que organiza un conjunto de elementos bajo un mismo nombre

#Unidimensionales : Los elementos se organizan uno tras otro bajo una misma dimensión --> Vectores
#Bidimensionales : Los elementos se organizan uno tras otro en dos dimensiones (matrices) --> Filas/Columnas

#Los arreglos distinguen cada uno de los elementos mediante un indice correspondiente --> posición
#Los arreglos en python los expresamos con un tipo de dato llamado List

#Arreglos estaticos --> Arrays fijos (ejemplo tengo un array de 5 elementos y en todo el programa va a tener 5 elementos sin posibilidad de achicarse o agrandarse)
#Arreglos dinamicos --> manejan memoria dinamica (list con sus metodos)

#No vamos a usar ningun metodo de la clase list --> Por ahora

#Definir un array vacio (no lo vamos hacer por ahora)
#mi_arreglo = []
#mi_arreglo = list()
#print(mi_arreglo)

#Array de 5 elementos
mi_arreglo = [5,2,3,4,1]
# mi_arreglo[5] 

# print(mi_arreglo)
cantidad_elementos = len(mi_arreglo)
print(f"Este arreglo tiene {cantidad_elementos} elementos")

#Acceso a los elementos

# print(f"Primer elemento: {mi_arreglo[0]}")
# print(f"Segundo elemento: {mi_arreglo[1]}")
# print(f"Tercer elemento: {mi_arreglo[2]}")
# print(f"Cuarto elemento: {mi_arreglo[3]}")
# print(f"Último elemento: {mi_arreglo[4]}")
# print(f"Último elemento: {mi_arreglo[-1]}") # SOLO FUNCIONA EN PYTHON
# print(f"Último elemento: {mi_arreglo[cantidad_elementos - 1]}")
# print(mi_arreglo[5])

#Modificar elementos en un arreglo

#Modificar el primer elemento
#mi_arreglo = [3,3,2,1,4] --> NO

# print(f"Array antes: {mi_arreglo}")

# #Modificar el primer elemento
# mi_arreglo[0] = 10
# #Modificar el segundo elemento
# mi_arreglo[1] = 20
# #Modificar el ultimo elemento
# mi_arreglo[4] = 30
# # mi_arreglo[-1] = 30#SOLO EN PYTHON
# # mi_arreglo[cantidad_elementos - 1] = 30

# # mi_arreglo[5] = 50

# print(f"Array despues: {mi_arreglo}")

#Movernos por el array
#Acceder mediante un for

#ACCEDER ELEMENTOS EN ARRAY USANDO FOR

#1.Mostrar los numeros del array

# #En el range no voy a poner nunca un num fijo sino el len(array)
# for i in range(len(mi_arreglo)):
#     print(mi_arreglo[i])
    
#2.Mostrar los elementos pares del array

#for i in range(len(mi_arreglo)) --> ESTO SIEMPRE IGUAL
# for i in range(len(mi_arreglo)):
#     numero = mi_arreglo[i]
#     if numero % 2 == 0:
#         #ES PAR
#         print("ES PAR")
#         print(f"Numero: {numero} - Indice: {i}")

#FOREACH --> No lo vamos a hacer por ahora, porque la idea de aprender algoritmia en arrays es movernos mediante indices.

# #NO LO VAMOS A USAR
# #2.Mostrar los elementos pares del array
# for numero in mi_arreglo:
#     if numero % 2 == 0:
#         #ACA NO PUEDO ACCEDER A LOS INDICES
#         print("ES PAR")
#         print(f"Numero: {numero}")

#Modificar arrays mediante for (Solo se puede con el for in range)

#1.Modificar todos los pares multiplicandolos por 10
#O sea tenia el numero 2 pasa a ser el 20

# print(f"Array antes: {mi_arreglo}")

# for i in range(len(mi_arreglo)):
#     numero = mi_arreglo[i]
#     if numero % 2 == 0:
#         mi_arreglo[i] = numero * 10

# print(f"Array despues: {mi_arreglo}")