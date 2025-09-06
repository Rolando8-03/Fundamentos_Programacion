print("Bienvenido")
num1=float(input("Escribe el precio del producto: $"))
num2=round(float(num1+num1*0.15),2)
if num1 < 0:
    print("No puedes escribir un precio negativo")
    exit()
print("El precio del producto más el impuesto es: $",num2)
