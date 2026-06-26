def mostrar_menu():
    print("1.Mostrar todos los datos cargados (imprimir la cadena general que contiene la información)\n2.Mostrar la edad promedio de los empleados.\n3.Mostrar el empleado más joven (nombre).\n4.Mostrar el empleado más grande (nombre).\n5.Mostrar la cantidad de empleados casados.\n6.Mostrar el porcentaje de empleados solteros sobre el total.\n7.Mostrar la edad máxima y mínima registrada.\n8.Mostrar el mayor sueldo\n9.Mostrar el sueldo promedio\n10.Salir.")

def ingresar_entero(mensaje: str, mensaje_error: str, minimo: int, maximo: int) -> int:
    """Solicita al usuario un número entero dentro de un rango y lo retorna.
    Repite hasta que el dato sea válido.
    """
    numero = int(input(mensaje))
    
    while numero < minimo or numero > maximo:
        print(mensaje_error)
        numero = int(input(mensaje))
        
    return numero
#print(ingresar_entero("Ingrese la nota(1-10): " , "ERROR LA NOTA DEBE ESTAR ENTRE (1-10)" , 1 , 10))

def ingresar_flotante(mensaje: str, mensaje_error: str, minimo: float, maximo: float) -> float:
    """Solicita al usuario un número flotante dentro de un rango y lo retorna.
    Repite hasta que el dato sea válido.
    """
    numero_flotante = float(input(mensaje))
    
    while numero_flotante < minimo or numero_flotante > maximo:
        print(mensaje_error)
        numero_flotante = float(input(mensaje))
    
    return numero_flotante
#print(ingresar_flotante("Ingrese la nota(1-10): " , "ERROR LA NOTA DEBE ESTAR ENTRE (1-10)" , 1 , 10))
    

def ingresar_cadena(mensaje: str, mensaje_error: str, cantidad_minima: int) -> str:
    """Solicita al usuario una cadena de texto con al menos una cantidad mínima de caracteres.
    Repite hasta que el dato sea válido.
    """
    cadena = input(mensaje)
    
    while len(cadena) < cantidad_minima:
        print(mensaje_error)
        cadena = input(mensaje)
    return cadena

#print(ingresar_cadena)("Ingrese una cadena de texto: " , "ERROR DE TIPO DE LONGITUD" , 5 ) 

def ingresar_estado_civil(mensaje: str, mensaje_error: str) -> str:
    """Solicita al usuario el estado civil de una persona permitiendo personalizar el mensaje a su gusto.
    Válida entre: “Soltero”, “Casado”, “Divorciado” o “Viudo”
    Repite hasta que el dato sea válido.
    """
    estado_civil = input(mensaje).lower()
    while estado_civil != "soltero" and estado_civil != "casado" and estado_civil != "divorciado" and estado_civil != "viudo": 
        print(mensaje_error)
        estado_civil = input(mensaje).lower()
        
    return estado_civil
        
def calcular_promedio(acumulador: float, contador: int) -> float | str:
    """Retorna el promedio (acumulador/contador) o un mensaje de error si el contador es 0."""
    
    if contador == 0: 
        return "ERROR"
    else:
        return acumulador / contador 
    
        
def calcular_porcentaje(parcial: int, total: int) -> float | str:
    """Retorna el porcentaje que representa 'parcial' sobre 'total'"""
    if total != 0:
         return (parcial / total) * 100
    else: 
        return "ERROR"

def obtener_minimo(valor: int, minimo_actual: int) -> int | float:
    """Retorna el nuevo mínimo entre valor y minimo_actual."""
    if valor < minimo_actual:
        return valor 
    else:
        return minimo_actual
    
#print(obtener_minimo(6,3))
        
def obtener_maximo(valor: int, maximo_actual: int) -> int | float:
    """Retorna el nuevo máximo entre valor y maximo_actual."""
    if valor > maximo_actual:
        return valor
    else:
        return maximo_actual 
    
def obtener_nombre_minimo(valor: int, minimo_actual: int,nombre:str,nombre_minimo:str) -> int | float:
    aux_edad_minima = obtener_minimo(valor, minimo_actual)
        
    if minimo_actual != aux_edad_minima:
        nombre_mas_joven = nombre
    else:
        nombre_mas_joven = nombre_minimo
    
    return nombre_mas_joven
    
#print(obtener_minimo(6,3))
        
def obtener_nombre_maximo(valor: int, maximo_actual: int,nombre:str,nombre_minimo:str) -> int | float:
    """Retorna el nuevo máximo entre valor y maximo_actual."""
    aux_edad_maxima = obtener_maximo(valor, maximo_actual)
        
    if maximo_actual != aux_edad_maxima:
        nombre_mas_viejo = nombre
    else:
        nombre_mas_viejo = nombre_minimo
    
    return nombre_mas_viejo
