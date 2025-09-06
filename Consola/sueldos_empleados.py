import os
salarios = []
print("Registro de sueldos de empleados")
while True:
    try:
        num = int(input("\nIngrese la cantidad de empleados: "))
        if num < 0:
            print("Valores negativos no se aceptan en este campo")
            continue
        else:
            break
    except ValueError:
        print("Error: Valor no válido")
        continue

for i in range (num):
    while True:
        try:
            num1 = float(input(f"\nIngrese el salario del empleado {i+1}: $"))
            if num1 <= 0:
                print("No puedes ganar eso")
                continue
            else:
                salarios.append(num1)
                break
        except ValueError:
            print("Error: Valor no válido")
            continue
        
os.system("cls")

def menu():
    print("\n---MENU---")
    print("1. Buscar salarios mayores")
    print("2. Sueldo promedio")
    print("3. Salir")

while True:
    menu()
    try:
        opcion = int(input("\nSeleccione una opción: "))
    except ValueError:
        print("Opción inválida. Intente de nuevo.")
        continue
    if opcion == 1:
        try:
            cantidad = float(input("Ingrese la cantidad para comparar: $"))
            mayores = [s for s in salarios if s > cantidad]
            print(f"\nHay {len(mayores)} empleados que ganan más de ${cantidad}.")
            if mayores:
                print("Salarios encontrados:", mayores)
            else:
                print("Ningún salario supera esa cantidad.")
        except ValueError:
            print("Error: Ingrese un número válido.")
        continue
    elif opcion == 2:
        promedio = sum(salarios) / len(salarios)
        print(f"\nEl sueldo promedio es: ${round(promedio, 2)}")
        continue
    elif opcion == 3:
        print("Programa finalizado.")
        break
    else:
        print("Opción no válida. Intente nuevamente.")