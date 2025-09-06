facultades = ["Ingeniería", "Ciencias Económicas", "Humanidades"]
transportes = ["bus", "motocicleta", "taxi", "bicicleta", "camina"]
conteo_general = {t: 0 for t in transportes}

for facultad in facultades:
    print(f"\nFacultad: {facultad}")
    conteo_facultad = {t: 0 for t in transportes}
    for carrera in range(1, 3):
        for estudiante in range(1, 6):
            while True:
                t = input(f"Carrera {carrera}, Estudiante {estudiante} - Medio de transporte: ").lower()
                if t in transportes:
                    conteo_facultad[t] += 1
                    conteo_general[t] += 1
                    break
                else:
                    print("Opción no válida. Intente con: bus, motocicleta, taxi, bicicleta o camina.")
    print("Totales por medio de transporte en esta facultad:")
    for t, cantidad in conteo_facultad.items():
        print(f"{t.capitalize()}: {cantidad}")

print("\nTotales generales por transporte:")
for t, cantidad in conteo_general.items():
    print(f"{t.capitalize()}: {cantidad}")