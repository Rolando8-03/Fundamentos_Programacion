# Listas para nombres y kilómetros
nombres = []
kms = []  # Matriz: filas = conductores, columnas = días (7 días)
total_kms = []

# Cantidad de conductores a registrar
num_conductores = int(input("¿Cuántos conductores desea registrar? "))

for i in range(num_conductores):
    nombre = input(f"Ingrese el nombre del conductor {i + 1}: ")
    nombres.append(nombre)

    # Registrar kilómetros por día
    kms_conductor = []
    print(f"Ingrese los kilómetros recorridos por {nombre} cada día de la semana:")
    for dia in range(7):
        while True:
            try:
                km = float(input(f"  Día {dia + 1}: "))
                if km < 0:
                    print("  No se permiten valores negativos.")
                    continue
                kms_conductor.append(km)
                break
            except ValueError:
                print("  Por favor ingrese un número válido.")
    kms.append(kms_conductor)

# Calcular total de kilómetros por conductor
for conductor_kms in kms:
    total_kms.append(sum(conductor_kms))

# Mostrar resultados
print("\nResumen de kilómetros recorridos por conductor:")
for i in range(num_conductores):
    print(f"{nombres[i]}: {total_kms[i]} km")
