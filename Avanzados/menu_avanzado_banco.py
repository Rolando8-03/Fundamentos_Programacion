#Menú de operaciones bancarias
print("Bienvenido")
while True:
    try:
        num1=float(input("Escriba el saldo inicial de su cuenta: $"))
        try:
            if num1<0:
                print("No puedes tener un saldo negativo en dicha cuenta")
                continue
        except ValueError:
            print("No se admiten caracteres")
        print("Escoja una de las siguientes opciones:")
        print("1. Vaciar cuenta")
        print("2. Depositar dinero")
        print("3. Retirar dinero")
        num=int(input())
        if num<=0 or num>3:
            print("Escoja una opción válida")
        if num==1:
            print("Su saldo actual es de $0.00")
            break
        try:
            if num==2:
                num2=float(input("Ingrese la cantidad a depositar: $"))
                if num2<0:
                    print("Depósito inválido")
                    continue
                num3=num2+num1
                print("Su saldo actual es de $",num3)
                break
        except ValueError:
            print("No se admiten caracteres")
        try:
            if num==3:
                num4=float(input("Ingrese la cantidad a retirar: $"))
                if num4<0 or num4>num1:
                    print("Retiro inválido")
                    continue
                num5=num1-num4
                print("Su saldo actual es de $",num5)
                break
        except ValueError:
            print("No se admiten caracteres")
    except ValueError:
        print("No se admiten caracteres")