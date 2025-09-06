#Encontrar el mayor de tres números
print("Bienvenido")
while True:
    try:
        num1=float(input("Ingrese el primer número: "))
        num2=float(input("Ingrese el segundo número: "))
        num3=float(input("Ingrese el tercer número: "))
        if num1>num2 and num1>num3:
            print("El número mayor es el primer número:",num1)
            break
        elif num2>num1 and num2>num3:
            print("El número mayor es el segundo número:",num2)
            break
        elif num2==num1==num3:
            print("Los tres números son iguales")
            break
        else:
            print("El número mayor es el tercer número:",num3)
            break
    except ValueError:
        print("No se admiten caracteres")