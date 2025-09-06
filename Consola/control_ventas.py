import os
print("Bienvenido al control de ventas")
lista = []
contador = 0
for i in range (4):
    contador += 1
    for i in range (7):
        while True:
            try:    
                num = float(input(f"\nIngrese el monto de venta que obtuvo el día {i+1} de la semana {contador}: $"))
                if num < 0:
                    print("No puede tener ventas negativas")
                    continue
                else: 
                    break
            except ValueError:
                print("Error: Valor no válido.")
        lista.append(num)
os.system("cls")
suma = sum(lista)
rango1 = lista[0:7]
rango2 = lista[7:14]
rango3 = lista[14:21]
rango4 = lista[21:28]
promedio1 = round(sum(rango1)/len(rango1),2) 
promedio2 = round(sum(rango2)/len(rango2),2)
promedio3 = round(sum(rango3)/len(rango3),2) 
promedio4 = round(sum(rango4)/len(rango4),2)
suma1 = sum(rango1) 
suma2 = sum(rango2) 
suma3 = sum(rango3) 
suma4 = sum(rango4)
mayor = max(lista) 
menor = min(lista)
dia_mayor = lista.index(mayor) + 1 
dia_menor = lista.index(menor) + 1
def menu():
    print("\n---MENÚ---")
    print("1. Promedio semanal")
    print("2. Total de ventas del mes")
    print("3. Día de mayor y menor venta")
    print("4. Ventas semanales")
    print("5. Salir")
while True:
    menu()
    try:
        num = int(input("\nIngrese la opción deseada: "))
    except ValueError:
        print("Error: Valor no válido")
        continue
    if num == 1:
        print(f"\nEl promedio de la semana 1 es de: {promedio1}")
        print(f"El promedio de la semana 2 es de: {promedio2}")
        print(f"El promedio de la semana 3 es de: {promedio3}")
        print(f"El promedio de la semana 4 es de: {promedio4}")
        continue
    elif num == 2:
        print(f"\nLas ventas totales del mes fueron de ${suma}")
        continue
    elif num == 3:
        print(f"\nLa mayor venta fue de ${mayor} en el día {dia_mayor}")
        print(f"La menor venta fue de ${menor} en el día {dia_menor}")
        continue
    elif num == 4:
        print(f"\nLas ventas de la semana 1 fueron de ${suma1}")
        print(f"Las ventas de la semana 2 fueron de ${suma2}")
        print(f"Las ventas de la semana 3 fueron de ${suma3}")
        print(f"Las ventas de la semana 4 fueron de ${suma4}")
        continue
    elif num == 5:
        print("Muchas gracias por usar el programa")
        break
    else:
        print("Opción no válida")