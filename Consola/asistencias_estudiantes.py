secciones = 3
dias = 5
estudiantes_por_seccion = 6

total_general = 0

for s in range(1, secciones + 1):
    total_seccion = 0
    print(f"\nSección {s}")
    for d in range(1, dias + 1):
        print(f"  Día {d}")
        for e in range(1, estudiantes_por_seccion + 1):
            while True:
                asistencia = input(f"    Estudiante {e} (A=asistió / N=no): ").upper()
                if asistencia in ["A", "N"]:
                    if asistencia == "A":
                        total_seccion += 1
                        total_general += 1
                    break
                else:
                    print("Ingrese 'A' o 'N'.")
    print(f"Asistencias en Sección {s}: {total_seccion}")

print(f"\nTotal general de asistencias: {total_general}")