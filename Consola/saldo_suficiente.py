#Determinar si hay saldo suficiente para una compra
print("Bienvenido")
try:
    while True:
        num1=float(input("Ingrese el precio del producto: $"))
        if num1<0:
            print("Escriba un precio válido")
        else:
            break
    num2=float(input("Ingrese el saldo disponible: $"))
    if num1>num2:
        print("SALDO INSUFICIENTE")
    else:
        print("SALDO SUFICIENTE")
except ValueError:
    print("No se aceptan caracteres")