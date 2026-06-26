#División 115-2 - Alumno: Romero, Mauro Eduardo

#Realizar una función para pedir un número por consola. La misma deberá seguir el siguiente prototipo

def get_int(mensaje:str, mensaje_error:str, minimo:int, maximo:int, reintentos:int) -> int|None:
    print(mensaje)
    intentos = 0
    datos = int(input("Ingresar número: "))
    while datos < minimo or datos > maximo:
        intentos += 1
        print(mensaje_error)
        if intentos == reintentos:
            print("Se ha quedado sin intentos")
            break
        datos = int(input("Reingrese el número: "))

    if intentos < reintentos:
        print(f"El número escrito es: {datos}\n¡Dato válidado!")      
    
    return datos

informacion = get_int("Bienvenido", "Información incorrecta", 1000, 9999, 3)

#Repetir el mismo procedimiento para un dato de tipo float.

def get_float(mensaje:str, mensaje_error:str, minimo:int, maximo:int, reintentos:int) -> float|None:
    print(mensaje)
    intentos = 0
    datos = float(input("Ingresar número: "))
    while datos < minimo or datos > maximo:
        intentos += 1
        print(mensaje_error)
        if intentos == reintentos:
            print("Se ha quedado sin intentos")
            break
        datos = float(input("Reingrese el número: "))

    if intentos < reintentos:
        print(f"El número escrito es: {datos}\n¡Dato válidado!")      
    
    return datos

informacion = get_float("Bienvenido", "Información incorrecta", 1000, 9999, 3)

# Teniendo en cuenta la función del punto 1, crear la función get_string. La misma validará la longitud de la cadena ingresada dado el parámetro recibido.