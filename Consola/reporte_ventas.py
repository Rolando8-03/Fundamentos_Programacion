#Control de venta de vigorón en feria universitaria UAM
print("Bienvenido al control de la venta de vigorón en UAM")
while True:
    try:
        num=int(input("Cantidad de clientes atendidos: "))
        if num<=0:
            print("Error: Valor no válido")
        else:
            break
    except ValueError:
        print("Error: Valor no Válido")
lista=[]
while True:
    try:
        num2=float(input("Ingrese el precio unitario del vigorón: C$"))
        if num2<=0:
            print("Error: Valor no válido")
        else:
            break
    except ValueError:
        print("Error: Valor no Válido")
for i in range(num):
    print(f"¿Cuántas porciones de vigorón compró el Cliente {i+1}?")
    while True:
        try:
            num1=int(input())
            if num1<=0:
                print("Error: Valor no válido")
            else:
                break
        except ValueError:
            print("Error: Valor no Válido")
    lista.append(num1)
print("\n---Resumen de Clientes---")
for i in range (len(lista)):
    num=lista[i]
    total=round(num*num2,2)
    print(f"Cliente {i+1}: {num} porciones - Total a pagar: C${total}")
print("\n---Resumen de Ventas---")
suma=sum(lista)
print(f"Se vendieron {suma} porciones")
ventas=round(suma*num2,2)
print("Se ha recaudado un total de C$",ventas)