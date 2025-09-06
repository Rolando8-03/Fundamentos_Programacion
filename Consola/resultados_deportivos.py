import os
resultados = []

while True:
    try:
        num = int(input("\nIngrese la cantidad de partidos jugados: "))
        if num < 0:
            print("Valores negativos no se aceptan en este campo")
            continue
        else:
            break
    except ValueError:
        print("Error: Valor no válido")
        continue

print("REGISTRO DE RESULTADOS DEPORTIVOS\n")

for i in range(num):
    partido = []
    print(f"Partido {i+1}")
    
    # Goles a favor
    while True:
        try:
            gf = int(input("  Goles a favor: "))
            if gf < 0:
                print("No puede ser un valor negativo")
                continue
            break
        except ValueError:
            print("Ingresa un número válido")
    partido.append(gf)
    
    # Goles en contra
    while True:
        try:
            gc = int(input("  Goles en contra: "))
            if gc < 0:
                print("No puede ser un valor negativo")
                continue
            break
        except ValueError:
            print("Ingresa un número válido")
    partido.append(gc)

    resultados.append(partido)

os.system("cls")

# Mostrar tabla
print("TABLA DE RESULTADOS (Goles a favor / Goles en contra):")
for i, partido in enumerate(resultados):
    print(f"Partido {i+1}: {partido[0]} / {partido[1]}")

# Calcular totales
total_favor = sum([p[0] for p in resultados])
total_contra = sum([p[1] for p in resultados])
diferencia = total_favor - total_contra

# Contar partidos ganados y perdidos
ganados = sum([1 for p in resultados if p[0] > p[1]])
perdidos = sum([1 for p in resultados if p[0] < p[1]])

# Mostrar análisis
print("\n--- ANÁLISIS ---")
print(f"Goles a favor: {total_favor}")
print(f"Goles en contra: {total_contra}")
print(f"Diferencia de goles: {diferencia}")

# Resultado final
if ganados > perdidos:
    print("El equipo ganó más partidos de los que perdió")
elif ganados < perdidos:
    print("El equipo perdió más partidos de los que ganó")
else:
    print("El equipo ganó y perdió la misma cantidad de partidos")
