estacion = input("Ingresar la estación del año (invierno/verano/otoño/primavera): ")

match estacion:
    case "invierno":
        print("Usted puede viajar a Bariloche")
    case "verano":
        print("Usted puede viajar a Mar del Plata y Cataratas")
    case "otoño":
        print("Usted puede viajar a cualquier lugar")
    case "primavera":
        print("Usted puede viajar a cualquier lugar menos Bariloche")
    case _:
        print("Usted no viaja")