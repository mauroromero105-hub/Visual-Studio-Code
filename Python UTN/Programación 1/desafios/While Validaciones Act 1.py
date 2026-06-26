# División 115 - 2. Alumno: Romero, Mauro Eduardo

# Pedir el ingreso de una clave. Validar que el ingreso del usuario sea correcto. Tendrá intentos indeterminados.

# clave = input("Ingrese su clave: ")

# while clave != "utn678":
#     print("Clave incorrecta")
#     clave = input("Reingrese su clave: ")

# print("Bienvenido al sistema")


# Pedir el ingreso de una clave. Validar que el ingreso del usuario sea correcto. Solo tendrá 3 intentos.


# clave = input("Ingrese su clave: ")
# intentos = 0

# while clave != "1234asdf":
#     intentos += 1 
#     print("CONTRASEÑA INCORRECTA")
#     if intentos == 3:
#         break
#     clave = input("Reingrese su clave: ")
# else:
#     print("CONTRASEÑA CORRECTA")

# Pedir al usuario el ingreso de una nota. La misma debe estar comprendida entre 1 y 10 inclusive.


# nota = int(input("Ingrese su nota (1-10): "))

# while nota < 1 or nota > 10:
#     print("Nota incorrecta")
#     nota = int(input("Reingrese su nota (1-10): "))
# print(f"Su nota es de: {nota}")


# Solicitarle al usuario el ingreso de un color. Validar que el mismo sea Rojo, Verde o Azul.


# color = input("Ingrese el color (azul/rojo/verde): ")

# while color != "azul" and color != "rojo" and color != "verde": 
#     print("Color incorrecto")
#     color = input("Reingrese el color (azul/rojo/verde): ")
# print(f"El color elegido es: {color}")


#                                           Integrador Validaciones

# Una empresa dedicada a la toma de datos para realizar estadísticas y censos, nos pide realizar la carga y validación de datos.
# Los datos requeridos son:
# Apellido
# Edad, entre 18 y 90 años inclusive.
# Estado civil: “Soltero/a”, ”Casado/a”, “Divorciado/a” o “Viudo/a”.
# Número de legajo: valor numérico de 4 cifras, sin ceros a la izquierda.

# Una vez ingresados y validados los datos, mostrarlos por pantalla.

# apellido = input("Ingrese su apellido: ")
# while len(apellido) < 3:
#     print("El apellido debe de tener más de 3 caracteres: ")
#     apellido = input("Reingrese su apellido: ")

# edad = int(input("Ingrese su edad: "))
# while edad > 90 or edad < 18:
#     print("Edad incorrecta")
#     edad = int(input("Reingrese su edad: "))


# estado_civil = input("Ingrese su estado civil (Soltero/a - Casado/a - Divorciado/a - Viudo/a): ")
# while estado_civil != "Soltero" and estado_civil != "Soltera" and estado_civil != "Casado" and estado_civil != "Casada" and estado_civil != "Divorciado" and estado_civil != "Divorciada" and estado_civil != "Viudo" and estado_civil != "Viuda":
#     print("Dato incorrecto")
#     estado_civil = input("Reingrese su estado civil: ")


# numero_legajo = int(input("Ingrese su número de legajo (4 cifras): "))
# while numero_legajo < 1000 or numero_legajo > 9999:
#     print("Número de legajo incorrecto")
#     numero_legajo = int(input("Reingrese su numero de legajo: "))

# print(f"Apellido: {apellido}")
# print(f"Edad: {edad}")
# print(f"Estado civil: {estado_civil}")
# print(f"Número de legajo: {numero_legajo}")

