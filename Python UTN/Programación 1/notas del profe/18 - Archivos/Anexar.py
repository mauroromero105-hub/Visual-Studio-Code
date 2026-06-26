#Anexar

#Si el archivo no existe, lo crea
#Si el archivo existe, lo sobreescribe
with open("archivo_3.txt","a") as archivo:
    #write --> Me permite escribir en mi archivo
    print(archivo.tell())
    archivo.write("\nMariano Fernandez")
    