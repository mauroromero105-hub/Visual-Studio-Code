import os

#Ruta absoluta --> Ruta completa del archivo
#C:/Archivos de programa/Rockstar Games/GTA V/gtav.exe

#Ruta relativa --> Donde estoy parado
#archivo.txt
#archivos/archivo_2.txt

#Ruta absoluta
#/Users/marianofernandez/Clase Archivos/archivo.txt

#1.Crear el objeto file y abrir el archivo -> Cuando abro un archivo se crea en memoria (RAM) un objeto de tipo file que me permite manipular los archivos que tengo en mi unidad de almacenamiento

# #Ruta relativa
# archivo = open("archivo.txt","r",encoding="utf-8")
# #Ruta absoluta
# #archivo = open("/Users/marianofernandez/Clase Archivos/archivo.txt")

# #2.Leer la información

# #Lee toda la información del archivo
# # texto = archivo.read()
# # print(texto)

# #Le puedo especificar al metodo read cuantos bytes leer
# # texto = archivo.read(5)
# # print(texto)

# #readline() --> Leer una linea del archivo

# # print(f"Puntero archivo: {archivo.tell()}")
# # linea = archivo.readline(5)
# # print(f"Puntero archivo: {archivo.tell()}")
# # print(linea,end="")
# # linea = archivo.readline()
# # print(f"Puntero archivo: {archivo.tell()}")
# # print(linea,end="")
# # linea = archivo.readline()
# # print(f"Puntero archivo: {archivo.tell()}")
# # print(linea,end="")
# # linea = archivo.readline()
# # print(f"Puntero archivo: {archivo.tell()}")
# # print(linea,end="")

# # archivo.seek(0)

# # print(f"Puntero archivo: {archivo.tell()}")
# # linea = archivo.readline()
# # print(f"Puntero archivo: {archivo.tell()}")
# # print(linea,end="")

# #Voy a usar el readlines solo si quiero guardar en una lista la informacion del archivo para usarla despues
# # lista_lineas = archivo.readlines()
# # print(lista_lineas)

# # for linea in lista_lineas:
# #     print(linea,end="")

# #El objeto file es iterable (se puede recorrer en un for) --> Alternativa más perfomante que el readlines
# for linea in archivo:
#     print(linea,end="")

# #3.Cerrar el archivo
# print("")
# print(archivo.closed)
# archivo.close()
# print(archivo.closed)
# del archivo

#MUCHOS PROGRAMADORES SE OLVIDAN DE CERRAR EL ARCHIVO

#Sentencia with -> Me permite abrir el archivo y dejar que el interprete de python lo cierre automaticamente.

#1.Crear el objeto file y abrir el archivo -> Cuando abro un archivo se crea en memoria (RAM) un objeto de tipo file que me permite manipular los archivos que tengo en mi unidad de almacenamiento

#archivo = open("archivo.txt","r",encoding="utf-8")

#RUTA RELATIVA
# with open("archivo.txt","r",encoding="utf-8") as archivo:
#     #2.Leer la información
#     for linea in archivo:
#         print(linea,end="")
        
#     print(f"\nEsta cerrado: {archivo.closed}")
# #3.Cierre del archivo (automatico)
# print(f"Esta cerrado: {archivo.closed}")
# del archivo

# with open("/Users/marianofernandez/Clase Archivos/archivo.txt","r",encoding="utf-8") as archivo:
#     #2.Leer la información
#     for linea in archivo:
#         print(linea,end="")
        
#     print(f"\nEsta cerrado: {archivo.closed}")
# #3.Cierre del archivo (automatico)
# print(f"Esta cerrado: {archivo.closed}")
# del archivo

if os.path.exists("archivo_2.txt"):
    print("EL ARCHIVO EXISTE")
    with open("archivo_2.txt","r",encoding="utf-8") as archivo:
        for linea in archivo:
            print(linea,end="")
    del archivo
else:
    print("EL ARCHIVO NO EXISTE")