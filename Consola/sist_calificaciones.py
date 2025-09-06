nombres = []
calificaciones = []
print("Bienvenido al sistema de calificaciones")

while True:
        try:
            num_estudiantes = int(input("Ingrese la cantidad de estudiantes: "))
            num_calificaciones = int(input("Ingrese la cantidad de calificaciones: "))
            if num_estudiantes < 0 or num_calificaciones < 0:
                print("Valores negativos no se aceptan en este campo")
                continue
            else:
                break
        except ValueError:
            print("Error: Valor no válido")

for i in range(num_estudiantes):
    nombre = input(f"Ingrese el nombre del estudiante {i + 1}: ")
    nombres.append(nombre)
    
    notas = []
    for j in range(num_calificaciones):
        while True:
            try:
                nota = float(input(f"  Ingrese la calificación {j + 1} de {nombre}: "))
                if 0 <= nota <= 100:
                    notas.append(nota)
                    break
                else:
                    print("  La calificación debe estar entre 0 y 100.")
            except ValueError:
                print("  Entrada no válida. Por favor ingrese un número.")
    calificaciones.append(notas)

print("\nPromedios finales:")
for i in range(num_estudiantes):
    promedio = sum(calificaciones[i]) / num_calificaciones
    print(f"{nombres[i]}: {promedio:.2f}")
