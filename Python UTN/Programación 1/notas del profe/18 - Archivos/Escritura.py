#Escritura

#Si el archivo no existe, lo crea
#Si el archivo existe, lo sobreescribe
with open("archivo_3.txt","w") as archivo:
    #write --> Me permite escribir en mi archivo
    archivo.write("Hola Mundo\n")
    archivo.write("Hola Mariano\n")
    archivo.write("Hola Division 115")
    
    #writelines -> Me permite es escribir una lista en mi archivo
    #lista_nombres = ["Mariano\n","Ana\n","Juan"]
    #tupla_nombres = ("Mariano\n","Ana\n","Juan")
    #archivo.writelines(tupla_nombres)
    