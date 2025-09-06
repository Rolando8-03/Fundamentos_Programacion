#Verificar si un número es par y es positivo
print("Bienvenido")
while True:
    try:
        num=float(input("Ingrese su número: "))
        if num>0 and num%2==0:
            print("El número es positivo y es par")
            break
        elif num<0 and num%2==0:
            print("El número no es positivo y es par")
            break
        elif num>0 and num%2!=0:
            print("El número es positivo y no es par")
            break
        elif num<0 and num%2!=0:
            print("El número no es positivo y no es par")
            break
        else:
            print("El número es 0 y es par")
            break
    except ValueError:
        print("No se admiten caracteres")
        continue