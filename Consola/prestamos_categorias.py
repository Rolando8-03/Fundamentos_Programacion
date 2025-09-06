categorias = ["Ingeniería", "Salud", "Derecho", "Literatura"]
subcategorias = [
    ["Civil", "Electrónica", "Sistemas"],
    ["Enfermería", "Medicina", "Odontología"],
    ["Penal", "Laboral", "Internacional"],
    ["Poesía", "Novela", "Teatro"]
]

total_general = 0

for i in range(len(categorias)):
    print(f"\nCategoría: {categorias[i]}")
    total_categoria = 0
    for j in range(len(subcategorias[i])):
        print(f"  Subcategoría: {subcategorias[i][j]}")
        total_subcategoria = 0
        for dia in range(1, 6):  # 5 días
            while True:
                try:
                    cantidad = int(input(f"    Día {dia} - Libros prestados: "))
                    if cantidad < 0:
                        print("     Inserta una cantidad mayor o igual a 0.")
                    else:
                        break  # Salir del bucle si la entrada es válida
                except ValueError:
                    print("     Entrada inválida. Por favor ingresa un número entero.")
            total_subcategoria += cantidad
        print(f"    Total de la semana para {subcategorias[i][j]}: {total_subcategoria}")
        total_categoria += total_subcategoria
    print(f"  Total semanal para la categoría {categorias[i]}: {total_categoria}")
    total_general += total_categoria

print(f"\nTOTAL GENERAL DE PRÉSTAMOS DE LA SEMANA: {total_general}")