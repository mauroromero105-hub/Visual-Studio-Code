#Es una estructura similar al if-elif pero la misma solo me permite evaluar por igualdad

#Yo ingreso un mes de año y tengo que decir en que estación estoy

#Enero|Febrero|Marzo --> Es Verano
#Abril|Mayo|Junio --> Es otoño
#Julio|Agosto|Septiembre --> Es invierno
#Octubre|Noviembre|Diciembre --> Es primavera

#No evalua una condicion lógica. Toma una variable y evalua todos los casos posibles por igualdad
# match variable

# mes = input("Ingrese el mes del año: ")

# match mes:
#     case "Enero" | "Febrero" | "Marzo":
#         print("Es verano")
#     case "Abril" | "Mayo" | "Junio":
#         print("Es otoño")
#     case "Julio" | "Agosto" | "Septiembre":
#         print("Es invierno")
#     case "Octubre" | "Noviembre" | "Diciembre":
#         print("Es primavera")
#     case _: #Caso por defecto (Si no es un str, un float o un int)
#         print("Mes invalido")        
#     #case (todas las palabras del mundo) (X)
        
#if evaluando todos los meses y negandolo (X) 


print("1.Jugar\n2.Ver estadisticas\n3.Cambiar dificultad\n4.Salir")
opcion = int(input("Ingrese una opcion: "))

#if-elif-else

if opcion == 1:
    print("JUGANDO")
elif opcion == 2:
    print("ESTADISTICAS JUGADOR")
elif opcion == 3:
    print("CAMBIAR DIFICULTAD")
elif opcion == 4:
    print("SALIENDO")
else:
    print("Opcion invalida")
    
#match

match opcion:
    case 1:
        print("JUGANDO")
    case 2:
        print("ESTADISTICAS JUGADOR")
    case 3:
        print("CAMBIAR DIFICULTAD")
    case 4:
        print("SALIENDO")
    case _:
        print("Opcion invalida")
    
#1.Jugar
#2.Ver estadisticas
#3.Cambiar dificultad
#4.Salir