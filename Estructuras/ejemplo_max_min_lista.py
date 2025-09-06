numeros = []
print("Bienvenido al mayor y menor de una lista")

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

mayor = max(numeros)
menor = min(numeros)
print("\nLista:")
print(numeros)
print(f"\nEl número mayor de la lista es {mayor}")
print(f"El número menor de la lista es {menor}")