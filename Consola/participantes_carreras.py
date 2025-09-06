carreras = ["Sistemas", "Marketing", "Derecho"]
total_general = 0

for carrera in carreras:
    total_carrera = 0
    print(f"\nCarrera: {carrera}")
    for año in range(1, 4):
        for seccion in range(1, 3):
            while True:
                try:
                    participantes = int(input(f"Año {año}, Sección {seccion} - Participantes: "))
                    if participantes < 0:
                        raise ValueError
                    break
                except ValueError:
                    print("Ingrese un número válido (mayor o igual a 0).")
            total_carrera += participantes
    print(f"Total en {carrera}: {total_carrera}")
    total_general += total_carrera

print(f"\nTotal general de participantes: {total_general}")
