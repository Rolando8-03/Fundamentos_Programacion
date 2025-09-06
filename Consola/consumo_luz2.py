edificios = ["Edificio A", "Edificio B", "Edificio C", "Edificio D"]
turnos = ["Mañana", "Tarde", "Noche"]
dias = 7

for edificio in edificios:
    total = 0
    print(f"\n{edificio}")
    for d in range(1, dias + 1):
        print(f"  Día {d}")
        for turno in turnos:
            while True:
                try:
                    kwh = float(input(f"    Turno {turno} - Consumo (kWh): "))
                    if kwh < 0:
                        raise ValueError
                    total += kwh
                    break
                except ValueError:
                    print("Dato inválido.")
    promedio = total / (dias * len(turnos))
    print(f"Total semanal: {total:.2f} kWh | Promedio diario: {promedio:.2f} kWh")
    