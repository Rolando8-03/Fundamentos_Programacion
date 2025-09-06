numeros = []
numeros1 = []
print("Bienvenido a la eliminación de duplicados")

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
            numero = int(input(f"\nIngrese el número {i + 1}: "))
            numeros.append(numero)
            break
        except ValueError:
            print("Error. Valor no válido")
            continue

for num1 in numeros:
    if num1 not in numeros1:
        numeros1.append(num1)
print("\nLista original:")
print(numeros)
print("\nLista sin duplicados:")
print(numeros1)
