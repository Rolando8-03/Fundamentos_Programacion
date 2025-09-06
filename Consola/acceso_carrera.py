carreras = ["Sistemas", "Marketing", "Derecho"]
opciones = ["estable", "intermitente", "no tiene"]
conteos_global = {o: 0 for o in opciones}

for carrera in carreras:
    conteos = {o: 0 for o in opciones}
    print(f"\nCarrera: {carrera}")
    for grupo in range(1, 4):
        for estudiante in range(1, 6):
            while True:
                acceso = input(f"Grupo {grupo}, Estudiante {estudiante} - Tipo de acceso: ").lower()
                if acceso in opciones:
                    conteos[acceso] += 1
                    conteos_global[acceso] += 1
                    break
                else:
                    print("Opciones: estable, intermitente, no tiene.")
    for tipo, cantidad in conteos.items():
        print(f"{tipo.capitalize()}: {cantidad}")

print("\nTotales generales:")
for tipo, cantidad in conteos_global.items():
    print(f"{tipo.capitalize()}: {cantidad}")