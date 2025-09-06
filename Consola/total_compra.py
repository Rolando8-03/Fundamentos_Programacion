print("Bienvenido")
num1=int(input("Escriba la cantidad adquirida del primer producto: "))
if num1<0:
    print("No existen las cantidades negativas")
    exit()
num2=float(input("Escriba el precio unitario del primer producto: $"))
if num2<0:
    print("No existe el precio negativo")
    exit()
num3=int(input("Escriba la cantidad adquirida del segundo producto: "))
if num3<0:
    print("No existen las cantidades negativas")
    exit()
num4=float(input("Escriba el precio unitario del segundo producto: $"))
if num4<0:
    print("No existe el precio negativo")
    exit()
num5=int(input("Escriba la cantidad adquirida del tercer producto: "))
if num5<0:
    print("No existen las cantidades negativas")
    exit()
num6=float(input("Escriba el precio unitario del tercer producto: $"))
if num6<0:
    print("No existe el precio negativo")
    exit()
num7=round(float(num1*num2+num3*num4+num5*num6),2)
print("El subtotal antes de impuestos es: $", num7)
num8=round(float(num7+num7*0.10),2)
print("El subtotal con el impuesto del 10% es: $", num8)
num9=round(float(num8-num8*0.05),2)
print("Se le aplicará un 5% a la compra hecha")
print("\n--- VALOR A PAGAR ---")
print("El total por la compra es: $", num9)
