#Verificar si un número está dentro de un rango válido
print("Bienvenido")
while True:
    try:
        num1=float(input("Ingrese un número: "))
        if num1>=100 and num1<=999:
            print("Número válido")
            break
        else:
            print("Número no válido")
            break
    except ValueError:
        print("Ingresa un número válido") 