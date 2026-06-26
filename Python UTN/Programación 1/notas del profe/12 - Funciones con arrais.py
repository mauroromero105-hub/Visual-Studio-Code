def funcion(array:list,numero_f:int) -> None:
    print(f"Numero_f dentro de funcion antes de modificar {numero_f}")
    print(f"id Numero_f dentro de funcion antes de modificar {id(numero_f)}")
    
    numero_f = 40
    
    # print(f"Array dentro de funcion {array}")
    # print(f"id Array dentro de funcion {id(array)}")
    print(f"Numero_f dentro de funcion {numero_f}")
    print(f"id Numero_f dentro de funcion {id(numero_f)}")
    
    for i in range(len(array)):
        array[i] *= 10
    
array_numeros = [1,3,5,7,9]
numero = 20

funcion(array_numeros,numero)

# print(f"Array fuera de la funcion {array_numeros} ")
# print(f"id Array fuera de funcion {id(array_numeros)}")
print(f"Numero fuera de la funcion {numero}")
print(f"id Numero fuera de funcion {id(numero)}")