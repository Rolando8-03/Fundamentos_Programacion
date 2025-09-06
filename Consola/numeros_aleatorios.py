import random
pares = []
impares = []

print("Bienvenido al análisis de números aleatorios")

while True:
    try:
        num1 = int(input("\nIngrese la cantidad de números aleatorios que desea crear: "))
        if num1 < 0:
            print("Valores negativos no se aceptan en este campo")
            continue
        else:
            break
    except ValueError:
        print("Error: Valor no válido")
        continue

while True:
    try:
        num2 = int(input("\nIngrese el primer parámetro para generar los números: "))
        if num1 < 0:
            print("Valores negativos no se aceptan en este campo")
            continue
        else:
            break
    except ValueError:
        print("Error: Valor no válido")
        continue

while True:
    try:
        num3 = int(input("\nIngrese el segundo parámetro para generar los números: "))
        if num1 < 0:
            print("Valores negativos no se aceptan en este campo")
            continue
        else:
            break
    except ValueError:
        print("Error: Valor no válido")
        continue

numeros = [random.randint(num2,num3) for i in range (num1)]

for num in numeros:
    if num % 2 == 0:
        pares.append(num)
    else:
        impares.append(num)

print("\nNúmeros aleatorios:")
print(numeros)
print("\n---ANÁLISIS---")
print("\nNúmeros pares:")
print(sorted(pares))
print(f"La suma de los números pares es de {sum(pares)}")
print(f"La cantidad de elementos en la lista de números pares es de {len(pares)}")
print(f"El número par mayor es {max(pares)} y el menor es {min(pares)}")
print(f"El promedio de los números pares es de {round(sum(pares)/len(pares),2)}")
print("\nNúmeros impares:")
print(sorted(impares))
print(f"La suma de los números impares es de {sum(impares)}")
print(f"La cantidad de elementos en la lista de números impares es de {len(impares)}")
print(f"El número impar mayor es {max(impares)} y el menor es {min(impares)}")
print(f"El promedio de los números impares es de {round(sum(impares)/len(impares),2)}")

with open("analisis_numeros.txt", "w") as archivo:
    archivo.write("ANÁLISIS DE NÚMEROS ALEATORIOS\n")
    archivo.write(f"Números generados: {numeros}\n\n")
        
    archivo.write("NÚMEROS PARES:\n")
    archivo.write(f"{sorted(pares)}\n")
    archivo.write(f"Suma: {sum(pares)}\n")
    archivo.write(f"Cantidad: {len(pares)}\n")
    archivo.write(f"Promedio: {round(sum(pares)/len(pares),2)}\n")
    archivo.write(f"Mayor: {max(pares)} - Menor: {min(pares)}\n\n")
        
    archivo.write("NÚMEROS IMPARES:\n")
    archivo.write(f"{sorted(impares)}\n")
    archivo.write(f"Suma: {sum(impares)}\n")
    archivo.write(f"Cantidad: {len(impares)}\n")
    archivo.write(f"Promedio: {round(sum(impares)/len(impares),2)}\n")
    archivo.write(f"Mayor: {max(impares)} - Menor: {min(impares)}\n")

print("\n✅ Archivo .txt creado")