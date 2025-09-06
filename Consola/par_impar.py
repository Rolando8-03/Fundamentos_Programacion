import statistics
from datetime import datetime

numeros = []
pares = []
impares = []
print("=== Analizador de Números ===\n")

while True:
    try:
        num = int(input("Ingrese la cantidad de números: "))
        if num <= 0:
            print("Debe ingresar al menos 1 número")
            continue
        break
    except ValueError:
        print("Error: Valor no válido")

for i in range(num):
    while True:
        try:
            numero = int(input(f"Número {i + 1}: "))
            numeros.append(numero)
            break
        except ValueError:
            print("Error: Valor no válido")

for num1 in numeros:
    if num1 % 2 == 0:
        pares.append(num1)
    else:
        impares.append(num1)

pares.sort()
impares.sort()

print(f"\n{'='*40}")
print("RESULTADOS:")
print(f"{'='*40}")
print(f"Total de números: {len(numeros)}")
print(f"Números pares ({len(pares)}): {pares}")
print(f"Números impares ({len(impares)}): {impares}")

if numeros:
    print(f"\nESTADÍSTICAS:")
    print(f"Promedio: {statistics.mean(numeros):.2f}")
    print(f"Máximo: {max(numeros)}")
    print(f"Mínimo: {min(numeros)}")
    print(f"Suma total: {sum(numeros)}")

if input("\n¿Guardar resultados? (s/n): ").lower() == 's':
    with open('resultados_numeros.txt', 'w') as f:
        f.write(f"Análisis de números - {datetime.now().strftime('%Y-%m-%d %H:%M')}\n")
        f.write(f"Números ingresados: {numeros}\n")
        f.write(f"Pares: {pares}\n")
        f.write(f"Impares: {impares}\n")
    print("Resultados guardados en 'resultados_numeros.txt'")