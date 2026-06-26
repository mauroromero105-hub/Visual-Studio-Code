calificación = float(input("Ingresar su calificacón: "))

if calificación <= 3:
    mensaje = "Desaprobado"
elif calificación <= 5:
    mensaje = "Aprobado"
else:
    mensaje = "Promoción directa"

print(f"Su nota es: {mensaje}")