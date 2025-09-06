edificios = ["Aulas", "Biblioteca", "Administración", "Laboratorios", "Cafetería"]
turnos = ["Mañana", "Tarde", "Noche"]
total_general = 0

for edificio in edificios:
    print(f"\nEdificio: {edificio}")
    total_edificio = 0
    for dia in range(1, 8):
        print(f"  Día #{dia}")
        for turno in turnos:
            while True:
                try:
                    consumo = float(input(f"    Turno {turno} - Consumo en kWh: "))
                    if consumo < 0:
                        raise ValueError
                    total_edificio += consumo
                    total_general += consumo
                    break
                except ValueError:
                    print("Valor inválido.")
    print(f"Total semanal para {edificio}: {total_edificio:.2f} kWh")

print(f"\nConsumo total semanal general: {total_general:.2f} kWh")