
#Divisioón 115-2. Alumno: Romero, Mauro Eduardo


# Tarifa base:
# Todas las facturas incluyen un cargo fijo de $7000 además del costo por consumo.
# El costo por metro cúbico (m³) de agua es de $200/m³.

# Bonificaciones y Recargos según tipo de cliente:

# Cliente Residencial:
# Si el consumo es menor a 30 m³, se aplica una bonificación del 10% sobre el costo del consumo.
# Si el consumo supera los 80 m³, se aplica un recargo del 15% sobre el costo del consumo.

# Cliente Comercial:
# Si el consumo es superior a 150 m³, se aplica una bonificación del 8% sobre el costo del consumo.
# Si el consumo supera los 300 m³, la bonificación aumenta al 12%.
# Si el consumo es menor a 50 m³, se aplica un recargo del 5%.

# Cliente Industrial:
# Si el consumo es superior a 500 m³, se aplica una bonificación del 20% sobre el costo del 
# consumo.
# Si el consumo supera los 1,000 m³, la bonificación aumenta al 30%.
# Si el consumo es menor a 200 m³, se aplica un recargo del 10%.

# Casos especiales:
# Si el cliente es Residencial y el total de la factura sin impuestos ni bonificaciones  es menor a $35000, se aplica un descuento adicional del 5%.
# En todos los casos, se aplica el IVA del 21% sobre el total.

# Requerimientos del programa:
# Solicitar al usuario:
# Cantidad de metros consumidos
# Tipo de cliente, que puede ser: Residencial, Comercial o Industrial.
# Calcular:
# Subtotal de consumo.
# Bonificaciones, si corresponde
# Recargos, si corresponde
# Subtotal, con recargos y bonificaciones.
# IVA aplicado (21%), si corresponde.
# Total final a pagar.
# Mostrar en pantalla el desglose de los cálculos.

metro_cubico = int(input("Ingresar metros cubicos: "))
tipo_cliente = input("Ingresar tipo de cliente (residencial/comercial/industrial): ")

cargo_fijo = 7000
costo_cubico = metro_cubico * 200
sub_total = cargo_fijo + costo_cubico

match tipo_cliente:
    case "residencial":
        if metro_cubico < 30:
            sub_total_2 = (sub_total * 0.10) - sub_total
        elif metro_cubico > 80:
            sub_total_2 = (sub_total * 0.15) + sub_total

        if sub_total < 35000:
            sub_total_2 = sub_total_2 - (sub_total_2 * 0.05) 
    case "comercial":
        if metro_cubico < 50:
            sub_total_2 = (sub_total * 0.05) + sub_total
        elif metro_cubico > 150:
            sub_total_2 = (sub_total * 0.08) - sub_total
        elif metro_cubico > 300:
            sub_total_2 = (sub_total * 0.12) - sub_total
        else:
            sub_total_2 = sub_total
    case "industrial":
        if metro_cubico < 200:
            sub_total_2 = (sub_total * 0.10) + sub_total
        elif metro_cubico > 500:
            sub_total_2 = (sub_total * 0.20) - sub_total
        elif metro_cubico > 1000:
            sub_total_2 = (sub_total * 0.30) - sub_total
        else:
            sub_total_2 = sub_total

iva = sub_total_2 * 0.21
total = sub_total_2 + iva

print(f"La tarifa base es de ${sub_total:.2f}")
print(f"El subtotal con recargas o bonificaciones según corresponda es de: ${sub_total_2:.2f}")
print(f"Con IVA(21%): ${iva:.2f}")
print(f"El total es de: ${total:.2f}")



