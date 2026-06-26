#Cargar nuestro arreglo tenemos dos tipos de carga

#Carga secuencial --> Cargar el array completa y ordenadamente

#Inicializacion del array --> "simula" la declaración de un array estatico

# mi_arreglo[5] = []
#Creo de antemano un array con 5 ceros
# mi_arreglo = [0,0,0,0,0]
mi_arreglo = [0] * 5 #SOLO FUNCIONA EN PYTHON PERO ES SIMILAR A LA DE DEL LENGUAJE C

print(f"Array antes {mi_arreglo}")

#Cargar un array con 5 numeros enteros

for i in range(len(mi_arreglo)):
    #1.Pedir el dato 
    numero = int(input("Ingrese un numero: "))
    #2.Guardarlo en el array
    mi_arreglo[i] = numero

# for i in range(5): --> NO
#     print(i)

print(f"Array despues {mi_arreglo}")
#print(mi_arreglo)
