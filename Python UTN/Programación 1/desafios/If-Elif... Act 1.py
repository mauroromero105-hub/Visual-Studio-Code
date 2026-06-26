altura = float(input("Ingresar la altura en cm: "))

if altura < 1.60:
    mensaje = "Base"
elif altura <= 1.79:
    mensaje = "Escolta"
elif altura <= 1.99:
    mensaje = "Alero"
else:
    mensaje = "Ala-Pivot o Pivot"

print(f"Su posición es: {mensaje}")