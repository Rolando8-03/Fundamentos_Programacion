calificaciones = []
print("Bienvenido al ingreso de calificaciones")

while True:
    try:
        num = int(input("\nIngrese la cantidad de calificaciones que desea agregar: "))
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
        entrada = input(f"\nIngrese la calificación {i + 1}: ")
        try:
            nota = float(entrada)
            if 0 <= nota <= 100:
                calificaciones.append(nota)
                break
            else:
                print("La calificación debe estar entre 0 y 100.")
                continue
        except ValueError:
            print("Error: Valor no válido")
            continue


calificaciones.sort()
promedio = sum(calificaciones) / len(calificaciones)

print("\nCalificaciones ingresadas (ordenadas):")
print(calificaciones)
print(f"\nPromedio de las calificaciones: {promedio:.2f}")