#División 115-2. Alumno: Romero, Mauro Eduardo

# Cada empleado encuestado deberá proporcionar la siguiente información:
#  ✔️ Nombre
#  ✔️ Edad (debe ser 18 años o más)
#  ✔️ Género (Masculino, Femenino, Otro)
#  ✔️ Tecnología elegida (IA, RV/RA, IOT)
# # El sistema deberá permitir ingresar los datos de 10 empleados mediante la terminal.

# 🔹 Análisis de Datos
# A partir de las respuestas, se deben calcular las siguientes métricas:
# 1️⃣ Cantidad de empleados de género masculino que votaron por IOT o IA, cuya edad esté entre 25 y 50 años (inclusive).
# 2️⃣ Porcentaje de empleados que NO votaron por IA, siempre y cuando:
# Su género no sea Femenino 
# Su edad está entre los 33 y 40 años.
# 3️⃣ Empleado masculino de mayor edad: Mostrar su nombre y la tecnología que votó.

# 🔹 Requisitos del Programa
#  ✔️ Los datos deben solicitarse y validarse correctamente.
#  ✔️ Utilizar variables adecuadas para almacenar la información y facilitar su análisis.
#  ✔️ Presentar los resultados de manera clara y organizada.

cantidad_empleado_IOT_IA = 0
empleado_no_IA = 0
contador = 0

while contador < 2:
    
    nombre = input("Ingresar su nombre: ")
    while len(nombre) < 3:
        print("EL NOMBRE DEBE DE CONTENER MAS DE 3 CARACTERES")
        nombre = input("Ingrese correctamente su nombre: ")
    
    edad = int(input("Ingresar su edad: "))
    while edad < 18:
        print("EDAD INSUFICIENTE")
        edad = int(input("Ingresar nuevamente su edad: "))
    
    genero = input("Ingresar su género (M)masculino; (F)femenino (O)otro: ")
    while genero != "M" and genero != "F" and genero != "O":
        print("CARACTERES INCORRECTOS")
        genero = input("Elija el caracter correcto (M/f/O): ")
    
    tecnologia = input("Ingrese la tecnología elegida (IOT/IA/RVRA): ")
    while tecnologia != "IOT"and tecnologia != "IA" and tecnologia != "RVRA":
        print("CARACTERES INCORRECTOS")
        tecnologia = input("Ingrese correctamente la tecnología: ")
    
    
    if genero == "M":
        if 50 >= edad >= 25 and tecnologia != "RVRA":
            cantidad_empleado_IOT_IA += 1
        else:
            cantidad_empleado_IOT_IA += 0
    
    if genero != "F":
        if 40 > edad > 33 and tecnologia != "IA":
            empleado_no_IA += 1
        else:
            empleado_no_IA += 0
    
    if genero == "M":
        print(f"Nombre: {nombre}\nTecnología: {tecnologia}")
    contador += 1


porcentaje_no_IA = (empleado_no_IA * 100) / contador
print(f"La cantidad de empleados masculinos que votaron IOT o IA son: {cantidad_empleado_IOT_IA}")
print(f"El porcentaje de empleados que no votaron IA son: {porcentaje_no_IA:.0f}%")