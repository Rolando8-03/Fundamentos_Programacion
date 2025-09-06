numeros = []
print("Bienvenido al ingreso de números")

while True:
    try:
        num = int(input("\nIngrese la cantidad de números que desea agregar: "))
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

numeros1 = numeros[::-1]
print("\nLista original:")
print(numeros)
print("\nLista invertida:")
print(numeros1)