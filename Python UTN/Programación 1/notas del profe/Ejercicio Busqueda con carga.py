#Ejemplo 1: Tengo que ir a una fiestas y quiero saber si estoy invitado

lista_nombres = ["Mariano","Jose","Ana","Juan","Maria"]
nombre_ingresado = input("Ingrese su nombre: ")
bandera = False
#False --> Si no esta invitado
#True --> Si esta invitado

for i in range(len(lista_nombres)):
    if lista_nombres[i] == nombre_ingresado:
        bandera = True
        #CUANDO ENCONTRO EL DATO A BUSCAR ROMPO EL FOR
        break

if bandera == True:
    print(f"{nombre_ingresado} esta invitado/a a la fiesta")
else:
    print(f"{nombre_ingresado} no esta invitado/a a la fiesta")
    
#Ejemplo 2: Quiero contar cuantos invitados se llaman como el nombre ingresado

lista_nombres = ["Mariano","Juan","Mariano","Mariano","Agostina","Jose","Jose","Ana","Maria"]
nombre_ingresado = input("Ingrese su nombre: ")
contador = 0

for i in range(len(lista_nombres)):
    if lista_nombres[i] == nombre_ingresado:
        contador += 1

if contador != 1:
    print(f"En la fiesta hay {contador} personas llamadas: {nombre_ingresado}")
else:
    print(f"En la fiesta hay {contador} persona llamada: {nombre_ingresado}")
