#Simulador de sistema de puntuación de conducta
print("Bienvenido")
while True:
    try:
        num=int(input("Ingresa tus puntos de conducta (0-10): "))
        if num<0 or num>10:
            print("Error: Valor no válido")
    except ValueError:
        print("Error: Valor no válido")
    if num==9 or num==10:
        print("Excelente")
        break
    elif num==7 or num==8:
        print("Bueno")
        break
    elif num==5 or num==6:
        print("Regular")
        break
    elif num<5 and num>=0:
        print("Deficiente")
        break