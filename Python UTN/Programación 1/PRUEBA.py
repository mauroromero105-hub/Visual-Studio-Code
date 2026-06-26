
def mostrar_calificaciones(array_participantes:list, matriz_calificacion) -> bool:
    retorno = False
    if type(matriz_calificacion) == list and len(matriz_calificacion) > 0 and type(array_participantes) == list and len(array_participantes) > 0:
        for i in range(len(array_participantes)):
            if type(matriz_calificacion[i]) == list:
                mostrar_calificacion(array_participantes,matriz_calificacion,i)
                retorno = True
    return retorno

def mostrar_nombre(cadena):
    if type(cadena) == str and len(cadena) > 0:
        nombre=""
        apellido=""
        espacio_encontrado = 0
        for i in range(len(cadena)):
            auxiliar = cadena[i]
            codigo = ord(auxiliar)

            if codigo == 32:
                espacio_encontrado += 1
                auxiliar = ""

            if espacio_encontrado == 0:
                nombre = nombre + auxiliar
            else:
                apellido = apellido + auxiliar
        nombre_completo = print(f"\nNombre: {nombre}\nApellido: {apellido}")

    return nombre_completo

def mostrar_calificacion(array_participante:list,matriz_calificacion:list,indice:int) -> bool:
    retorno = False
    if type(matriz_calificacion) == list and len(matriz_calificacion) > 0 and type(array_participante) == list and len(array_participante) > 0 and type(matriz_calificacion[indice]) == list:
        promedio = suma_y_promedio(matriz_calificacion, indice, "col")
        mostrar_nombre(array_participante[indice])
        for col in range(len(matriz_calificacion[indice])):
            print(f"JURADO {col + 1}: {matriz_calificacion[indice][col]}")
        print(f"PROMEDIO: {promedio:.2f}/10")
        retorno = True

    return retorno

def sumar_calificaciones(matriz:list,indice:int, modo:str) -> int | float:
    suma = 0
    
    if type(modo) == str:
        if modo == "col":
            if type(matriz) == list and indice < len(matriz) and indice >= 0:
                if type(matriz[indice]) == list:
                    for col in range(len(matriz[indice])):
                        if type(matriz[indice][col]) == int or type(matriz[indice][col]) == float:
                            suma += matriz[indice][col]
        elif modo == "fil":
            if type(matriz) == list:
                for fil in range(len(matriz)):
                    if indice < len(matriz[fil]) and indice >= 0 and type(matriz[fil]) == list:
                        if type(matriz[fil][indice]) == int or type(matriz[fil][indice]) == float:
                            suma += matriz[fil][indice]
        else:
            print("Error, elija fil(fila) o col(columna)")
    else:
        print("Error, caracter invalido(Solo letras)")

    return suma

def calcular_promedio(matriz: list, indice: int, total: float, modo:str) -> float:
    cantidad = 0
    if type(matriz) == list and len(matriz) > 0:

        if type(modo) == str:
            if modo == "col":
                cantidad = len(matriz[indice])
            elif modo == "fil":
                cantidad = len(matriz)
            else:
                print("Error, elija fil(fila) o col(columna)")
        else:
            print("Error, caracter invalido(Solo letras)")

    promedio = total / cantidad
    return promedio

def suma_y_promedio(matriz: list, indice:int, modo:str) -> float:
    if type(matriz) == list and len(matriz) > 0:
        suma_total = sumar_calificaciones(matriz, indice, modo)
        promedio = calcular_promedio(matriz, indice, suma_total, modo)
    return promedio

def a_minuscula(caracter):
    codigo = ord(caracter)
    if 65 <= codigo <= 90:      # A–Z
        return chr(codigo + 32)# convertir a minúscula
    return caracter

def encontrar_coincidencias(texto, patron):
    if len(patron) > len(texto):
        return False

    for i in range(len(patron)):
        encontrado = a_minuscula(texto[i])   # <- aquí
        coincidencia = a_minuscula(patron[i])  # <- y aquí
        if encontrado != coincidencia:
            return False

    return True

def conseguir_apellido(nombre_completo): 
    apellido = ""
    espacio_encontrado = 0
    caracteres_apellido = 0

    for i in range(len(nombre_completo)):
        auxiliar = nombre_completo[i]
        codigo = ord(auxiliar)

        if codigo == 32:
            espacio_encontrado = 1
            continue

        if espacio_encontrado == 1:
            apellido = apellido + auxiliar
            caracteres_apellido += 1

    if espacio_encontrado == 0 or caracteres_apellido == 0:
        print("Error: no se encontró el apellido.")
        
    return apellido

# def obtener_apellido(nombre_completo):
#     # Buscar el espacio que separa nombre y apellido
#     pos_espacio = -1
#     for i in range(len(nombre_completo)):
#         if nombre_completo[i] == " ":
#             pos_espacio = i
#             break

#     # Si no hay apellido
#     if pos_espacio == -1:
#         return nombre_completo  # se toma como único bloque

#     # Crear string del apellido (copia manual)
#     apellido = ""
#     for j in range(pos_espacio + 1, len(nombre_completo)):
#         apellido += nombre_completo[j]

#     return apellido

def buscar_participante_por_apellido(array_participantes, matriz_votos):
    retorno = False
    # Pedir apellido
    patron = input("Ingrese apellido o parte del apellido: ")

    # Arreglo de resultados SIN append
    resultados = [None]
    coincidencias = 0

    for i in range(len(array_participantes)):
        
        apellido = conseguir_apellido(array_participantes[i])

        if encontrar_coincidencias(apellido, patron) == True:
            # Guardar coincidencia
            resultados[coincidencias] = i

            # Redimensionar algorítmicamente
            nuevo = [None] * (len(resultados) + 1)
            for j in range(len(resultados)):
                nuevo[j] = resultados[j]
            resultados = nuevo

            coincidencias += 1
    retorno = True
    # Si no hubo coincidencias
    if coincidencias == 0:
        print("\nNo se encontraron participantes con ese apellido.")
        retorno = False
    
    # Mostrar resultados encontrados
    if retorno == True:
        print("\nCoincidencias encontradas:\n")
        for c in range(coincidencias):
            pos = resultados[c]
            mostrar_calificacion(array_participantes, matriz_votos, pos )

    return retorno




array_nombres = ["Frente UTN","Frente Uts","Frente UTN","Frente LIS","Frente FRE"]
matriz_calificacion = [
    [8,6,9],
    [9,2,8],
    [2,1,2],
    [1,1,1],
    [4,4,4],
]

buscar_participante_por_apellido(array_nombres, matriz_calificacion)
#

# def recorrer_fila(matriz):
#     retorno = False
#     for fil in range(len(matriz)):
#         for col in range(len(matriz[fil])):
#             print(f"linea {fil + 1}: {matriz[fil][col]}")
#     retorno = True

#     return retorno

# resultado = recorrer_fila(matriz_calificacion)