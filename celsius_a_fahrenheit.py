#Ejercicio - Celsius a Fahrenheit
print("Ejercicio1-Celsius a Fahrenheit")
print("1.- Celsius a Fahreinheit")
print("2.- Fahreinheit a Celsius")
try:
    opcion = input("Elige una opción (1 o 2)")
    if opcion == "1":
        Celsius = float(input("Grados Celsius: "))
        Fahreinheit = (Celsius * 9/5) + 32
        print(f"{Celsius}°C equivalen a {Fahreinheit:.1f}°F")
    elif opcion == "2":
        Fahreinheit = float(input("Grados Fahreinheit: "))
        Celsius = (Fahreinheit - 32)* 5/9
        print(f"{Fahreinheit}°F equivalen a {Celsius:.1f}°C")
    else:
        print("Opción no válida")
except ValueError:
    print("Error de ingreso de datos")
