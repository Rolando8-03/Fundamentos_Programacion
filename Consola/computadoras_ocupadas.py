import random

laboratorios = 2
filas = 5
columnas = 4

for lab in range(1, laboratorios + 1):
    ocupadas = 0
    libres = 0
    print(f"\nLaboratorio {lab}")
    for fila in range(filas):
        for columna in range(columnas):
            estado = random.choice(["ocupada", "libre"])  # Simulación
            print(f"  Computadora ({fila+1},{columna+1}): {estado}")
            if estado == "ocupada":
                ocupadas += 1
            else:
                libres += 1
    print(f"Resumen - Ocupadas: {ocupadas}, Libres: {libres}")