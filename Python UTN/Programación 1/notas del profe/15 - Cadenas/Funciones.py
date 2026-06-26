import random

def contar_letra(cadena:str,letra:str) -> int:
    #Validar lo que corresponde
    #Por ejemplo la letra no puede tener más de un caracter
    contador = 0
    
    for i in range(len(cadena)):
        if cadena[i] == letra:
            contador += 1

    return contador

def modificar_elemento_cadena(cadena:str,indice:int,nuevo_valor:str) -> str:
    cadena_nueva = ""
    
    for i in range(len(cadena)):
        if i == indice:
            #cadena_nueva[i] = nuevo_valor #NO SE PUEDE
            cadena_nueva += nuevo_valor
        else:
            cadena_nueva += cadena[i]
            
    return cadena_nueva

def reemplazar_cadena(cadena_original:str,caracter:str,reemplazo:str) -> str:
    cadena_copia = ""

    for i in range(len(cadena_original)):
        if cadena_original[i] == caracter:
            cadena_copia += reemplazo
        else:
            cadena_copia += cadena_original[i]
            
    return cadena_copia

def crear_cadena_aleatoria(cantidad_letras:int) -> str:
    cadena_copia = ""
    
    for i in range(cantidad_letras):
        valor_ascii = random.randint(65,90)
        caracter = chr(valor_ascii)
        cadena_copia += caracter
    
    return cadena_copia

def convertir_mayuscula(cadena:str) -> str:
    cadena_copia = ""
    
    for i in range(len(cadena)):
        valor_ascii = ord(cadena[i])
        
        #Tengo que verificar si ese caracter esta en minuscula
        if valor_ascii >= 97 and valor_ascii <= 122:
            valor_ascii_mayus = valor_ascii - 32
            mayuscula = chr(valor_ascii_mayus)
            cadena_copia += mayuscula
        else:
            cadena_copia += cadena[i]
            
    return cadena_copia

def es_entero(cadena:str) -> bool:
    if len(cadena) > 0:
        #Todos las cadenas son numeros enteros hasta que se demuestre lo contrario
        retorno = True
        
        for i in range(len(cadena)):
            valor_ascii = ord(cadena[i])
            if valor_ascii > 57 or valor_ascii < 48:
                retorno = False
                break
    else:
        retorno = False
    
    return retorno

def verificar_numero(numero:str) -> int:
    while es_entero(numero) == False:
        print("ERROR NO ES UN NUMERO")
        numero = input("Reingrese la nota: (1-10) ")

    numero_int = int(numero)
    
    return numero_int

def bubble_sort(arreglo:list, desc = False) -> list:
    if not desc:
        #Ordenamiento por burbujeo ascendente
        for i in range(len(arreglo) - 1):
            for j in range(i + 1, len(arreglo)):
                if arreglo[i] > arreglo[j]:
                    temp = arreglo[i]
                    arreglo[i] = arreglo[j]
                    arreglo[j] = temp
    else:
        #Ordenamiento por burbujeo descendiente
        for i in range(len(arreglo) - 1):
            for j in range(i + 1, len(arreglo)):
                if arreglo[i] < arreglo[j]:
                    temp = arreglo[i]
                    arreglo[i] = arreglo[j]
                    arreglo[j] = temp

    return arreglo

lista_nombres = ["Jose","Ana","Pedro","Zoe","Mariano"]
print(f"ANTES DE ORDENAR: {lista_nombres}")

#bubble_sort(lista_nombres,True) #Z-A
bubble_sort(lista_nombres,False) #A-Z

print(f"DESPUES DE ORDENAR: {lista_nombres}")