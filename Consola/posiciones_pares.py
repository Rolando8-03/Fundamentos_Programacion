numeros = []
print("Bienvenido a la suma de posiciones pares")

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

suma_posiciones_pares = sum(numeros[i] for i in range(0, len(numeros), 2))

print("\nLista ingresada:")
print(numeros)
print(f"Suma de elementos en posiciones pares: {suma_posiciones_pares}")