def prueba(numero:int,lista:list):
    numero = 30
    lista.append(10)
    print("DENTRO DE LA FUNCION")
    print(f"Variable numero {numero}")
    print(f"Variable lista {lista}")
    
lista = [1,3,5] #MUTABLE --> Una vez definidas puede ser modificadas sin importar su visibilidad
numero = 20 #INMUTABLE
prueba(numero,lista)

print("DENTRO DEL MAIN")
print(f"Variable numero {numero}")
print(f"Variable lista {lista}")
