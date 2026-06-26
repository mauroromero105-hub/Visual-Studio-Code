def saludar():
    global nombre#Darle prioridad a la variable global y entonces la local no existira
    #DENTRO DE FUNCION
    nombre = "Juan"#Variable local nombre
    #A falta de una variable local, dentro de una función va a buscar la global
    print(f"Dentro de la funcion: {nombre}")
    #nombre = "Juan"
    
#FUERA DE FUNCION (variables globales)

nombre = "Mariano"#Variable global nombre
saludar()
print(f"Fuera de la función: {nombre}")