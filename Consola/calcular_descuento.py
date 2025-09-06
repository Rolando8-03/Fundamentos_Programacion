print("Bienvenido")
x=str(input("Escriba el nombre del producto: "))
num1=int(input("Escriba la cantidad del producto adquirido: "))
num2=float(input("Escriba el precio unitario del producto adquirido: $"))
if num2<0:
    print("No existe el precio negativo")
    exit()
num3=int(input("Escriba el porcentaje de descuento (sin %): "))
if num3<0:
    print("No existe el porcentaje negativo")
    exit()
num4=num1*num2
num5=round(num4-num4*(num3/100),2)
print("El total a pagar por", f"{x} es de ${num5}")