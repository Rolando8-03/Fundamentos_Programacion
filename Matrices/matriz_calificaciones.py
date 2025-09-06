import os

# Crear matriz vacía (4 materias x 3 parciales)
calificaciones = []
materias = ["Matemática", "Lenguaje", "Ciencias", "Historia"]

# Ingreso de datos
print("REGISTRO DE CALIFICACIONES")
for i in range(4):
    fila = []
    print(f"\nIngrese las 3 calificaciones de la materia: {materias[i]}")
    for j in range(3):
        while True:
            try:
                nota = int(input(f"  Parcial {j+1}: "))
                if nota < 0 or nota > 100:
                    print("La nota debe estar entre 0 y 100")
                    continue
                break
            except ValueError:
                print("Valor no válido")
        fila.append(nota)
    calificaciones.append(fila)

os.system("cls")

# Mostrar matriz
print("MATRIZ DE CALIFICACIONES:")
for i in range(4):
    print(f"{materias[i]}: {calificaciones[i]}")

# Calcular promedios por materia
print("\nPROMEDIOS POR MATERIA:")
for i in range(4):
    promedio = round(sum(calificaciones[i]) / 3, 2)
    print(f"{materias[i]}: {promedio}")

# Encontrar la calificación más alta
mayor = max([max(fila) for fila in calificaciones])
print(f"\nLa calificación más alta de todas es: {mayor}")