#En un diccionario vamos a crear datos concretos sobre algo
#Por ejemplo
#Alumno,Profesor,Empleado

#CREACION DE UN DICCIONARIO 
#Ejemplo alumno --> Legajo, Nombre, Apellido, Genero, Edad y Nota Final

#FORMA A 

# alumno = dict([
#     ("legajo",11111),
#     ("nombre","Mariano"),
#     ("apellido","Fernandez"),
#     ("genero","Masculino"),
#     ("edad",50),
#     ("nota_final",8)
# ])

#FORMA B 
# alumno = {
#     "legajo":11111,
#     "nombre":"Mariano",
#     "apellido":"Fernandez",
#     "genero":"Masculino",
#     "edad":50,
#     "nota_final":8
# }

#FORMA C
# alumno = {}
# alumno["legajo"] = 11111
# alumno["nombre"] = "Mariano"
# alumno["apellido"] = "Fernandez"
# alumno["genero"] = "Masculino"
# alumno["edad"] = 50
# alumno["nota_final"] = 8

# print(alumno)


#ACCESO A VALORES

# alumno = {}
# alumno["legajo"] = 11111
# alumno["nombre"] = "Mariano"
# alumno["apellido"] = "Fernandez"
# alumno["genero"] = "Masculino"
# alumno["edad"] = 50
# alumno["nota_final"] = 8

#Puedo acceder mediante su clave

# print(f"Nombre: {alumno['nombre']}")
# # print(f"Edad: {alumno['eda']}")#ERROR (clave inexistente)
# print(f"Edad: {alumno['edad']}")

#GET --> Obtiene el valor de un diccionario
# print(f"Nombre: {alumno.get("nombre")}")
# print(f"Nombre: {alumno.get("nombr")}")#En vez de romper devuelve None
# print(f"Nombre: {alumno.get("nombr","DATO NO ENCONTRADO")}")#Puedo meter un valor por defecto de error

#MODIFICACION DE VALORES

# alumno = {}
# alumno["legajo"] = 11111
# alumno["nombre"] = "Mariano"
# alumno["apellido"] = "Fernandez"
# alumno["genero"] = "Masculino"
# alumno["edad"] = 50
# alumno["nota_final"] = 8

# print(f"Diccionario antes: {alumno}")

# # alumno["nombre"] = "Jose"
# # alumno["nombr"] = "Jose"
# # alumno["edad"] = 35
# # alumno["nota_final"] = 6

# # alumno.update({"nota_trimestre 1":8,"nota_trimestre 2":7,"nota_trimestre 3":6}) #AGREGANDO
# # alumno.update({"nombre":"Jose","edad":35,"nota_final":6}) #MODIFICANDO

# print(f"Diccionario despues: {alumno}")

# alumno = {}
# alumno["legajo"] = 11111
# alumno["nombre"] = "Mariano"
# alumno["apellido"] = "Fernandez"
# alumno["genero"] = "Masculino"
# alumno["edad"] = 50
# alumno["nota_final"] = 8

#del alumno["nombre"]
#print(alumno)

#CLEAR --> LIMPIA EL DICCIONARIO DEJANDOLO VACIO
# print(f"Antes del clear : {alumno}")
# alumno.clear()
# print(f"Despues del clear : {alumno}")

#POP --> ELIMINA UN ELEMENTO EN MI DICCIONARIO Y LO DEVUELVE

# print(f"Antes del pop: {alumno}")
# nombre = alumno.pop("nombre")
# print(f"Despues del pop: {alumno}")
# print(f"Elemento eliminado: {nombre}")

#RECORRER DICCIONARIO

alumno = {}
alumno["legajo"] = 11111
alumno["nombre"] = "Mariano"
alumno["apellido"] = "Fernandez"
alumno["genero"] = "Masculino"
alumno["edad"] = 50
alumno["nota_final"] = 8

# for clave in alumno:
#     print(f"{clave}:{alumno[clave]}")

#KEYS()

# lista_claves = list(alumno.keys())
# print(lista_claves)

# for clave in alumno.keys():
#     print(clave)

# for clave in alumno:
#     print(clave)

#VALUES()

# lista_valores = list(alumno.values())
# print(lista_valores)

# for valor in alumno.values():
#     print(valor)

# for clave in alumno:
#     print(alumno[clave])

#ITEMS()

# for clave,valor in alumno.items():
#     print(f"{clave} : {valor}")
    
# for clave in alumno:
#     print(f"{clave}:{alumno[clave]}")

