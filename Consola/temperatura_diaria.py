import os

# Matriz 3x24: 3 días, 24 horas cada día
temperaturas = []

print("Registro de temperaturas cada hora durante 3 días (24h/día)\n")

# Ingreso de temperaturas
for dia in range(3):
    dia_temperaturas = []
    print(f"Ingrese las temperaturas para el día {dia + 1}:")
    for hora in range(24):
        while True:
            try:
                temp = float(input(f"  Hora {hora}: "))
                # Puedes agregar rangos válidos si quieres, por ejemplo -50 a 50 grados
                if temp < -100 or temp > 100:
                    print("  Temperatura fuera de rango. Intenta de nuevo.")
                    continue
                break
            except ValueError:
                print("  Ingresa un número válido.")
        dia_temperaturas.append(temp)
    temperaturas.append(dia_temperaturas)

os.system("cls")

# Procesar y mostrar resultados
for dia in range(3):
    dia_temperaturas = temperaturas[dia]
    temp_max = max(dia_temperaturas)
    temp_min = min(dia_temperaturas)
    promedio = round(sum(dia_temperaturas) / 24, 2)
    hora_max = dia_temperaturas.index(temp_max)
    
    print(f"Día {dia + 1}:")
    print(f"  Temperatura máxima: {temp_max}° a la hora {hora_max}")
    print(f"  Temperatura mínima: {temp_min}°")
    print(f"  Temperatura promedio: {promedio}°\n")