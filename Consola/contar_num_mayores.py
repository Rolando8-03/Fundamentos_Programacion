numeros = []
print("Bienvenido al contador de elementos mayores")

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

for i in range(num):
    while True:
        try:
            numero = float(input(f"\nIngrese el número {i + 1}: "))
            numeros.append(numero)
            break
        except ValueError:
            print("Error. Valor no válido")
            continue

while True:
    try:
        num1 = float(input("\nIngrese un número para contar los números mayores: "))
        break
    except ValueError:
        print("Error: Valor no válido")
        continue

contador = sum(1 for num in numeros if num > num1)

print("\nNúmeros ingresados:")
print(numeros)
print(f"Números mayores que {num1}: {contador}")