#Necesitamos un sistema que me permita cargar 5 notas de los alumnos de mi universidad (1 al 10)
#Tenemos que mostrar la suma y el promedio total (En un array es re fácil)
#Tenemos que mostrar las notas de los promocionados

notas_alumnos = [0] * 5
suma_notas = 0
bandera = False

print(f"Array antes {notas_alumnos}")

for i in range(len(notas_alumnos)):
    #Pedir la nota
    nota = int(input(f"Ingrese la nota {i + 1}: (1-10) "))
    
    #Validar nota
    while nota > 10 or nota < 1:
        print("ERROR LA NOTA DEBE SER ENTRE 1 y 10")
        nota = int(input(f"Reingrese la nota {i + 1}: (1-10) "))
    
    #Guardar la nota
    notas_alumnos[i] = nota
    suma_notas += nota

promedio_notas = suma_notas / len(notas_alumnos)

print(f"El promedio de las notas es de: {promedio_notas}")
print(f"Array despues {notas_alumnos}")

for i in range(len(notas_alumnos)):
    if notas_alumnos[i] >= 6:
        print(f"Nota: {notas_alumnos[i]} - Indice: {i}")
        bandera = True
        
if bandera == False:
    print("NO HAY NINGUN PROMOCIONADO")
