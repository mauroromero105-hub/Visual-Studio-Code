from Funciones import *
import os

#Pedir 5 empleados (Acá tienen que estar los contadores y acumuladores,maximos y minimos) --> Como no podemos recuperar la información ingresada ya que no vimos arrays no podemos hacer esto en una función tiene que ser si o si en el main.
# nombre1 = ingresar_cadena("Ingresar el nombre del empleado:", "Ha ingresado un nombre invalido.",3)
# edad1 = ingresar_entero("Ingresar su edad: ", "Edad fuera de rango.", 18, 90)
# sueldo1 = ingresar_flotante("Ingresar su sueldo: ","Sueldo invalido.",600000,3200000)
# estado_civil1 = ingresar_estado_civil("Ingrese su estado civil: ","Estado civil invalido.")
# legajo1 = ingresar_entero("Ingrese su numero de legajo: ","Numero de legajo invalido.",1000,9999)

# nombre2 = ingresar_cadena("Ingresar el nombre del empleado:", "Ha ingresado un nombre invalido.",3)
# edad2 = ingresar_entero("Ingresar su edad: ", "Edad fuera de rango.", 18, 90)
# sueldo2 = ingresar_flotante("Ingresar su sueldo: ","Sueldo invalido.",600000,3200000)
# estado_civil2 = ingresar_estado_civil("Ingrese su estado civil: ","Estado civil invalido.")
# legajo2 = ingresar_entero("Ingrese su numero de legajo: ","Numero de legajo invalido.",1000,9999)

# nombre3 = ingresar_cadena("Ingresar el nombre del empleado:", "Ha ingresado un nombre invalido.",3)
# edad3 = ingresar_entero("Ingresar su edad: ", "Edad fuera de rango.", 18, 90)
# sueldo3 = ingresar_flotante("Ingresar su sueldo: ","Sueldo invalido.",600000,3200000)
# estado_civil3 = ingresar_estado_civil("Ingrese su estado civil: ","Estado civil invalido.")
# legajo3 = ingresar_entero("Ingrese su numero de legajo: ","Numero de legajo invalido.",1000,9999)

# nombre4 = ingresar_cadena("Ingresar el nombre del empleado:", "Ha ingresado un nombre invalido.",3)
# edad4 = ingresar_entero("Ingresar su edad: ", "Edad fuera de rango.", 18, 90)
# sueldo4 = ingresar_flotante("Ingresar su sueldo: ","Sueldo invalido.",600000,3200000)
# estado_civil4 = ingresar_estado_civil("Ingrese su estado civil: ","Estado civil invalido.")
# legajo4 = ingresar_entero("Ingrese su numero de legajo: ","Numero de legajo invalido.",1000,9999)

# nombre5 = ingresar_cadena("Ingresar el nombre del empleado:", "Ha ingresado un nombre invalido.",3)
# edad5 = ingresar_entero("Ingresar su edad: ", "Edad fuera de rango.", 18, 90)
# sueldo5 = ingresar_flotante("Ingresar su sueldo: ","Sueldo invalido.",600000,3200000)
# estado_civil5 = ingresar_estado_civil("Ingrese su estado civil: ","Estado civil invalido.")
# legajo5 = ingresar_entero("Ingrese su numero de legajo: ","Numero de legajo invalido.",1000,9999)

# empleados = f"{nombre1}\n{edad1}\n{sueldo1}\n{estado_civil1}\n{legajo1}\n\n{nombre2}\n{edad2}\n{sueldo2}\n{estado_civil2}\n{legajo2}\n\n"


cadena_general = ""
acumulador_edad = 0
contador = 0
cantidad_casados = 0
cantidad_soltero = 0
bandera = True
acumulador_sueldo = 0

for i in range(1):
    print(f"\n--- Ingreso de empleado {i+1} ---")
    nombre = ingresar_cadena("Ingrese nombre: ", "Error. El nombre debe tener al menos 3 caracteres.", 3)
    edad = ingresar_entero("Ingrese edad: ", "Error. Edad inválida.", 18, 90)
    estado_civil = ingresar_estado_civil("Ingrese estado civil: ", "Error. Estado civil inválido.")
    legajo = ingresar_entero("Ingrese legajo (4 cifras): ", "Error. Legajo inválido.", 1000, 9999)
    sueldo = ingresar_flotante("Ingrese sueldo: ", "Error. Sueldo fuera de rango.", 600000, 3200000)

    empleado = f"Nombre: {nombre} | Edad: {edad} | Estado civil: {estado_civil} | Legajo: {legajo} | Sueldo: ${sueldo}\n"
    
    cadena_general += empleado
    acumulador_edad += edad
    acumulador_sueldo += sueldo
    contador += 1
    if estado_civil == "casado":
        cantidad_casados += 1
    elif estado_civil == "soltero":
        cantidad_soltero += 1
    if bandera == True:
        edad_maxima = edad
        edad_minima = edad
        nombre_mas_joven = nombre
        nombre_mas_viejo = nombre
        sueldo_mayor = sueldo
        bandera = False
    else:
        nombre_mas_joven = obtener_nombre_minimo(edad,edad_minima,nombre,nombre_mas_joven)
        nombre_mas_viejo = obtener_nombre_maximo(edad,edad_maxima,nombre,nombre_mas_viejo)
        edad_minima = obtener_minimo(edad,edad_minima)
        edad_maxima = obtener_maximo(edad,edad_maxima)

        
        sueldo_mayor = obtener_maximo(sueldo, sueldo_mayor)



input("Ingrese una tecla para continuar...")

while True:
    os.system("cls")#WINDOWS
    #os.system("clear")#MAC/LINUX
    mostrar_menu()
    opcion = ingresar_entero("Su opcion: ","Reingrese opcion (1-10): ",1,10)
        
    if opcion == 1:
        print("\n Información de todos los empleados:")
        print(cadena_general)
    elif opcion == 2:
        promedio = calcular_promedio(acumulador_edad, contador)
        print(f"El promedio de edad de los empleados es: {promedio}")
    elif opcion == 3:
        print(f"El empleado más joven es: {nombre_mas_joven}")
    elif opcion == 4:
        print(f"El empleado más viejo es: {nombre_mas_viejo}")
    elif opcion == 5:
        print(f"La cantidad de empleados casados es: {cantidad_casados}")
    elif opcion == 6:
        porcentaje_solteros = calcular_porcentaje(cantidad_soltero, contador)
        print(f"El porcentaje de empleados solteros es: {porcentaje_solteros}%")
    elif opcion == 7:
        print(f"La edad máxima es: {edad_maxima}\nLa edad minima es: {edad_minima}")
    elif opcion == 8:
        print(f"El mayor sueldo es de: {sueldo_mayor}$")
    elif opcion == 9:
        promedio_sueldo = calcular_promedio(acumulador_sueldo, contador)
        print(f"El promedio de sueldos de los empleados es de: {promedio_sueldo}$")
    elif opcion == 10:
        print("Saliendo...")
        break
    
    input("Ingrese una tecla para continuar...")