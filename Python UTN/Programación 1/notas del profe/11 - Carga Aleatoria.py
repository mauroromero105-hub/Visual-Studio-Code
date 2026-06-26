#La carga aleatoria me da la libertad total de guardar el elemento en el indice/posicion que yo quiera, permitiendome parar la carga cuando yo quiera.

mi_arreglo = [None] * 5 #SOLO FUNCIONA EN PYTHON PERO ES SIMILAR A LA DE DEL LENGUAJE C

print(f"Array antes {mi_arreglo}")

respuesta = "si"

#El while la primera vez va a ser verdadero
while respuesta == "si":
    #Pedir el dato
    numero = int(input("Ingrese un numero: "))
    #Pedir donde se guarda el dato
    indice = int(input("Ingrese el indice donde se guarda el dato: "))
    
    while indice >= len(mi_arreglo) or indice < 0:
        print("HUBO UN ERROR")
        indice = int(input("Reingrese el indice donde se guarda el dato: "))

    #Guardar ese dato
    mi_arreglo[indice] = numero
    #Preguntar al usuario si seguir
    respuesta = input("¿Deseo continuar? si/no: ")

print("USTED CARGO LOS SIGUIENTES DATOS")

for i in range(len(mi_arreglo)):
    if mi_arreglo[i] != None:
        print(f"Numero: {mi_arreglo[i]} -  Indice: {i}")

