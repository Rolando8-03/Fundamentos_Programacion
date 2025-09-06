numeros = []
print("Bienvenido al ingreso de números enteros")

while True:
    try:
        num = int(input("\nIngrese la cantidad de números enteros que desea agregar: "))
        if num < 0:
            print("Valores negativos no se aceptan en este campo")
            continue
        else:
            break
    except ValueError:
        print("Error: Valor no válido")
        continue

for i in range(num):
    while True:
        try:
            numero = float(input(f"\nIngrese el número {i + 1}: "))
            numeros.append(numero)
            break
        except ValueError:
            print("Error. Valor no válido")
            continue

numeros.sort()
suma_total = sum(numeros)

print("\nNúmeros ingresados (ordenados):")
print(numeros)
print(f"Suma total: {suma_total}")